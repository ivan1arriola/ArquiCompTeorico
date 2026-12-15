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

test('shuffle returns every question once and leaves the source array unchanged', () => {
  const source = [...questions];
  const shuffled = shuffleQuestions(source, () => 0);
  assert.deepEqual(source, questions);
  assert.deepEqual(shuffled.map((q) => q.id).sort(), ['q1', 'q2', 'q3']);
});
