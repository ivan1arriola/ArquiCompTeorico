import { escapeHtml } from '../dom.js';

/** Renderiza el panel inicial y resume el contenido disponible. */
export function renderHome({ chapters, questions, problems, progress }) {
  return `
    <section class="hero"><div class="hero-copy">
      <p class="eyebrow">Facultad de Ingeniería · Universidad de la República</p>
      <h1>Arquitectura de Computadoras</h1>
      <p>Un espacio de estudio para recorrer el libro, practicar preguntas reales y experimentar con los mecanismos de la arquitectura.</p>
      <a class="button button-primary" href="#/libro">Abrir el libro</a>
    </div><div class="hero-mark" aria-hidden="true"><span>AC</span><i></i><i></i><i></i></div></section>
    <section class="stats-grid" aria-label="Contenido del sitio">
      <article class="stat-card"><span class="stat-value">${chapters.length}</span><span class="stat-label">Capítulos</span><span class="stat-note">Libro V7</span></article>
      <article class="stat-card"><span class="stat-value">${questions.length}</span><span class="stat-label">Preguntas</span><span class="stat-note">Exámenes reales</span></article>
      <article class="stat-card"><span class="stat-value">${problems.length}</span><span class="stat-label">Problemas</span><span class="stat-note">Resueltos paso a paso</span></article>
      <article class="stat-card"><span class="stat-value">${progress.known}</span><span class="stat-label">Preguntas dominadas</span><span class="stat-note">${progress.review} para repasar</span></article>
    </section>
    <section class="section-block"><div class="section-heading"><div><p class="eyebrow">Elegí cómo estudiar</p><h2>Tu espacio de trabajo</h2></div></div>
      <div class="feature-grid">
        <a class="feature-card" href="#/libro"><span class="feature-index">01</span><h3>Libro</h3><p>Consultá los capítulos y sus referencias a las Notas originales.</p><span class="feature-link">Explorar capítulos →</span></a>
        <a class="feature-card" href="#/tarjetas"><span class="feature-index">02</span><h3>Tarjetas</h3><p>Practicá las preguntas teóricas y registrá qué sabés y qué debés repasar.</p><span class="feature-link">Practicar preguntas →</span></a>
        <a class="feature-card" href="#/ejercicios"><span class="feature-index">03</span><h3>Ejercicios</h3><p>Volvé sobre los seis problemas resueltos de los últimos exámenes.</p><span class="feature-link">Ver problemas →</span></a>
        <a class="feature-card" href="#/simulador"><span class="feature-index">04</span><h3>Simulador</h3><p>Experimentá con dos controladores que comparten la línea INT.</p><span class="feature-link">Abrir simulador →</span></a>
        <a class="feature-card" href="./paginas/es-interrupciones/"><span class="feature-index">05</span><h3>Guía de E/S e interrupciones</h3><p>Libro interactivo desde cero: simulador de pila del 8086, 8259, calculadoras y ejercicios de prácticos y exámenes.</p><span class="feature-link">Abrir la guía →</span></a>
        <a class="feature-card" href="./paginas/espumita/"><span class="feature-index">06</span><h3>Lavarropas Espumita</h3><p>Segundo parcial 2026, problema 2: letra original y animación del ejercicio de principio a fin.</p><span class="feature-link">Ver el ejercicio →</span></a>
        <a class="feature-card" href="./paginas/hamming/"><span class="feature-index">07</span><h3>Hamming (7,4)</h3><p>Codificar y decodificar paso a paso, con calculadora y ejemplos de exámenes.</p><span class="feature-link">Practicar →</span></a>
        <a class="feature-card" href="./paginas/punto-flotante/"><span class="feature-index">08</span><h3>Punto flotante IEEE 754</h3><p>Capítulo completo: algoritmos del curso, todas las preguntas del banco resueltas y calculadoras paso a paso.</p><span class="feature-link">Estudiar →</span></a>
        <a class="feature-card" href="./paginas/ca1-ca2/"><span class="feature-index">09</span><h3>Natural, Ca1, Ca2 y desplazamiento</h3><p>Capítulo completo con overflow, banderas, tabla de 4 bits, preguntas del banco resueltas y calculadoras.</p><span class="feature-link">Estudiar →</span></a>
        <a class="feature-card" href="./paginas/practica/"><span class="feature-index">10</span><h3>Práctica</h3><p>Problemas de exámenes, parciales y talleres con la letra original y la solución oficial por parte.</p><span class="feature-link">Practicar →</span></a>
        <a class="feature-card" href="./paginas/imagenes-rgb/"><span class="feature-index">11</span><h3>Imágenes RGB (8086)</h3><p>Examen 23/07/2026: entender el ejercicio y pasos que se desbloquean hasta la respuesta oficial, con su errata verificada.</p><span class="feature-link">Resolver →</span></a>
      </div>
    </section>
    <section class="notice notice-muted"><strong>Sobre el estado del libro.</strong> Algunas extracciones todavía tienen cotejo pendiente con los PDF originales. Esos avisos se conservan en cada capítulo y no deben interpretarse como una validación completa.</section>
    <p class="source-note">${escapeHtml('Material basado en las fuentes del repositorio ArquiCompTeorico.')}</p>
  `;
}
