import test from 'node:test';
import assert from 'node:assert/strict';
import { searchContent } from '../assets/js/services/search.js';

test('search ignores accents and case and returns the best matching chapter or question', () => {
  const index = [
    { id: 'cap-16', type: 'chapter', title: 'Interrupciones', text: 'detección por flanco y por nivel', href: '#/libro/cap-16' },
    { id: 'q-8', type: 'question', title: 'Mecanismo de atención', text: 'interrupciones en el 8086', href: '#/tarjetas?q=q-8' },
  ];
  const results = searchContent(index, 'DETECCION por FLANCO');
  assert.equal(results.length, 1);
  assert.equal(results[0].id, 'cap-16');
});
