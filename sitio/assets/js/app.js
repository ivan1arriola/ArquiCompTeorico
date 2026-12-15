import { parseRoute } from './router.js';
import { createProgressStore } from './services/progress-store.js';
import { filterQuestions, shuffleQuestions } from './services/cards.js';
import { searchContent } from './services/search.js';
import { createInterruptionsModel } from './simulators/interruptions-model.js';
import { renderHome } from './views/home.js';
import { renderBookIndex, renderChapter } from './views/book.js';
import { renderCards } from './views/cards.js';
import { renderProblemsIndex, renderProblem } from './views/problems.js';
import { renderSimulator } from './views/simulator.js';
import { renderSearchResults } from './views/search.js';
import { escapeHtml } from './dom.js';

const ROOT_URL = new URL('../../', import.meta.url);
const main = document.querySelector('#app');
const navigation = document.querySelector('.primary-nav');
const searchForm = document.querySelector('#global-search');
const searchInput = document.querySelector('#search-query');

const memoryStorage = () => {
  const values = new Map();
  return {
    getItem: (key) => values.has(key) ? values.get(key) : null,
    setItem: (key, value) => values.set(key, value),
    removeItem: (key) => values.delete(key),
  };
};

let progress;
try {
  progress = createProgressStore(window.localStorage);
} catch {
  progress = createProgressStore(memoryStorage());
}

const state = {
  chapters: [],
  questions: [],
  problems: [],
  searchIndex: [],
  filters: { topic: 'all', exam: 'all', course: 'all', kind: 'all' },
  cardIndex: 0,
  lastCardQuery: '',
  shuffledIds: null,
  revealed: false,
  simulator: createInterruptionsModel('level'),
  renderVersion: 0,
  loaded: false,
};

/** Fetches generated JSON relative to the site root, including on GitHub Pages. */
async function fetchData(filename) {
  const response = await fetch(new URL(`data/${filename}`, ROOT_URL));
  if (!response.ok) throw new Error(`No se pudo cargar ${filename} (${response.status}).`);
  return response.json();
}

/** Fetches generated HTML content without relying on the current hash route. */
async function fetchContent(relativePath) {
  const cleanPath = relativePath.split('#')[0];
  const response = await fetch(new URL(cleanPath, ROOT_URL));
  if (!response.ok) throw new Error(`No se pudo cargar el contenido (${response.status}).`);
  return response.text();
}

/** Loads the generated catalog once and keeps it in memory during navigation. */
async function loadApplicationData() {
  const [chapters, questions, problems, searchIndex] = await Promise.all([
    fetchData('chapters.json'),
    fetchData('questions.json'),
    fetchData('problems.json'),
    fetchData('search-index.json'),
  ]);
  state.chapters = chapters;
  state.questions = questions;
  state.problems = problems;
  state.searchIndex = searchIndex;
  state.loaded = true;
}

/** Updates the navigation state to match the active application section. */
function updateNavigation(section) {
  for (const link of navigation.querySelectorAll('a[data-section]')) {
    if (link.dataset.section === section) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
}

/** Returns the filtered deck, respecting the current shuffle order if present. */
function getFilteredQuestions() {
  const filtered = filterQuestions(state.questions, state.filters);
  if (!state.shuffledIds) return filtered;
  const byId = new Map(filtered.map((question) => [question.id, question]));
  return state.shuffledIds.map((id) => byId.get(id)).filter(Boolean);
}

/** Builds the card-study view from the active filters and saved progress. */
function renderCardView(route) {
  const filtered = getFilteredQuestions();
  if (route.query && route.query !== state.lastCardQuery) {
    const requestedIndex = filtered.findIndex((question) => question.id === route.query);
    if (requestedIndex >= 0) state.cardIndex = requestedIndex;
    state.lastCardQuery = route.query;
  }
  state.cardIndex = Math.max(0, Math.min(state.cardIndex, filtered.length - 1));
  const current = filtered[state.cardIndex] || null;
  const stats = progress.getStats();
  const currentStatus = current ? progress.getStatus(current.id) : null;
  return renderCards({
    questions: state.questions,
    filtered,
    current,
    position: state.cardIndex,
    total: filtered.length,
    progress: { ...stats, current: currentStatus },
    filters: state.filters,
    revealed: state.revealed,
  });
}

/** Renders one route and ignores stale asynchronous loads after fast navigation. */
async function render() {
  const version = ++state.renderVersion;
  const route = parseRoute();
  if (route.section !== 'tarjetas' || !route.query) state.lastCardQuery = '';
  updateNavigation(route.section);
  main.setAttribute('aria-busy', 'true');
  try {
    if (!state.loaded) await loadApplicationData();
    if (version !== state.renderVersion) return;

    let html = '';
    if (route.section === 'inicio') {
      html = renderHome({
        chapters: state.chapters,
        questions: state.questions,
        problems: state.problems,
        progress: progress.getStats(),
      });
    } else if (route.section === 'libro' && route.id) {
      const chapter = state.chapters.find((item) => item.id === route.id);
      if (!chapter) html = '<section class="empty-state"><h1>Capítulo no encontrado</h1><a href="#/libro">Volver al índice</a></section>';
      else {
        const chapterHtml = await fetchContent(chapter.html);
        if (version !== state.renderVersion) return;
        html = renderChapter(chapter, chapterHtml, state.chapters);
      }
    } else if (route.section === 'libro') {
      const presentation = await fetchContent('content/book/presentation.html');
      if (version !== state.renderVersion) return;
      html = renderBookIndex(state.chapters, presentation);
    } else if (route.section === 'tarjetas') {
      html = renderCardView(route);
    } else if (route.section === 'ejercicios' && route.id) {
      const problem = state.problems.find((item) => item.id === route.id);
      if (!problem) html = '<section class="empty-state"><h1>Problema no encontrado</h1><a href="#/ejercicios">Volver a ejercicios</a></section>';
      else {
        const problemHtml = await fetchContent(problem.html);
        if (version !== state.renderVersion) return;
        html = renderProblem(problem, problemHtml, state.problems);
      }
    } else if (route.section === 'ejercicios') {
      html = renderProblemsIndex(state.problems);
    } else if (route.section === 'simulador') {
      html = renderSimulator(state.simulator.getState());
    } else if (route.section === 'buscar') {
      html = renderSearchResults(route.query, searchContent(state.searchIndex, route.query));
    } else {
      html = '<section class="empty-state"><h1>Sección no encontrada</h1><a href="#/inicio">Ir al inicio</a></section>';
    }
    if (version !== state.renderVersion) return;
    main.innerHTML = html;
    main.setAttribute('aria-busy', 'false');
    if (route.section === 'ejercicios' && route.id) {
      const problem = state.problems.find((item) => item.id === route.id);
      if (problem) requestAnimationFrame(() => document.getElementById(problem.anchor)?.scrollIntoView({ block: 'start' }));
    }
  } catch (error) {
    if (version !== state.renderVersion) return;
    main.innerHTML = `<section class="error-state"><h1>No se pudo cargar el contenido</h1><p>${escapeHtml(error.message)}</p><button class="button button-primary" data-action="retry">Reintentar</button></section>`;
    main.setAttribute('aria-busy', 'false');
  }
}

/** Moves to another card and hides its answer until explicitly requested. */
function moveCard(direction) {
  const filtered = getFilteredQuestions();
  if (!filtered.length) return;
  state.cardIndex = Math.max(0, Math.min(filtered.length - 1, state.cardIndex + direction));
  state.revealed = false;
  render();
}

/** Handles delegated actions so dynamically rendered views need no inline code. */
function handleAction(action) {
  const current = getFilteredQuestions()[state.cardIndex];
  if (action === 'retry') return render();
  if (action === 'reveal-answer') state.revealed = !state.revealed;
  else if (action === 'next') return moveCard(1);
  else if (action === 'previous') return moveCard(-1);
  else if (action === 'shuffle') {
    state.shuffledIds = shuffleQuestions(getFilteredQuestions()).map((question) => question.id);
    state.cardIndex = 0;
    state.revealed = false;
  } else if (action === 'mark-known' && current) {
    progress.setStatus(current.id, 'known');
    state.revealed = true;
  } else if (action === 'mark-review' && current) {
    progress.setStatus(current.id, 'review');
    state.revealed = true;
  } else if (action === 'reset') state.simulator.reset();
  else if (action === 'detect') state.simulator.detect();
  else if (action === 'poll') state.simulator.poll();
  else if (action === 'request-A') state.simulator.request('A');
  else if (action === 'request-B') state.simulator.request('B');
  else if (action === 'ack-A') state.simulator.acknowledge('A');
  else if (action === 'ack-B') state.simulator.acknowledge('B');
  render();
}

main.addEventListener('click', (event) => {
  const button = event.target.closest('[data-action]');
  if (button && !button.disabled) handleAction(button.dataset.action);
});

main.addEventListener('change', (event) => {
  const filter = event.target.closest('[data-filter]');
  if (filter) {
    state.filters[filter.dataset.filter] = filter.value;
    state.cardIndex = 0;
    state.shuffledIds = null;
    state.revealed = false;
    render();
  }
  if (event.target.id === 'detection-mode') {
    state.simulator = createInterruptionsModel(event.target.value);
    render();
  }
});

searchForm.addEventListener('submit', (event) => {
  event.preventDefault();
  const query = searchInput.value.trim();
  window.location.hash = `/buscar?q=${encodeURIComponent(query)}`;
});

window.addEventListener('hashchange', render);

/** Registers the service worker so the text content remains available offline. */
async function registerOfflineSupport() {
  if (!('serviceWorker' in navigator)) return;
  try {
    await navigator.serviceWorker.register(new URL('../../service-worker.js', import.meta.url));
  } catch (error) {
    console.warn('No se pudo registrar el modo sin conexión:', error);
  }
}

render();
registerOfflineSupport();
