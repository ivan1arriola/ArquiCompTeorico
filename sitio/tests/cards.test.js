import test from 'node:test';
import assert from 'node:assert/strict';
import { filterQuestions, shuffleQuestions } from '../assets/js/services/cards.js';

const questions = [
  { id: 'q1', topic: 'Intel 8086', exam: '12/2025' },
  { id: 'q2', topic: 'Intel 8086', exam: '02/2026' },
  { id: 'q3', topic: 'Caché', exam: '12/2025' },
];

test('question filters combine topic and exam instead of replacing each other', () => {
  assert.deepEqual(filterQuestions(questions, { topic: 'Intel 8086', exam: '02/2026' }).map((q) => q.id), ['q2']);
  assert.deepEqual(filterQuestions(questions, { topic: 'all', exam: '12/2025' }).map((q) => q.id), ['q1', 'q3']);
});

test('filters by course and by kind of evaluation', () => {
  const deck = [
    { id: 'a', topic: 'T', exam: '12/2025', course: 'nuevo', kind: 'examen' },
    { id: 'b', topic: 'T', exam: '07/2014', course: 'viejo', kind: 'examen' },
    { id: 'c', topic: 'T', exam: 'Práctico 7 (curso vigente)', course: 'nuevo', kind: 'practico' },
  ];
  assert.deepEqual(filterQuestions(deck, { course: 'nuevo' }).map((q) => q.id), ['a', 'c']);
  assert.deepEqual(filterQuestions(deck, { kind: 'examen' }).map((q) => q.id), ['a', 'b']);
  assert.deepEqual(filterQuestions(deck, { course: 'nuevo', kind: 'practico' }).map((q) => q.id), ['c']);
  assert.deepEqual(filterQuestions(deck, { kind: 'parcial' }), []);
});

test('shuffle returns every question once and leaves the source array unchanged', () => {
  const source = [...questions];
  const shuffled = shuffleQuestions(source, () => 0);
  assert.deepEqual(source, questions);
  assert.deepEqual(shuffled.map((q) => q.id).sort(), ['q1', 'q2', 'q3']);
});
