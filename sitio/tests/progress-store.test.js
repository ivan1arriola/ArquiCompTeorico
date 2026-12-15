import test from 'node:test';
import assert from 'node:assert/strict';
import { createProgressStore } from '../assets/js/services/progress-store.js';

function memoryStorage() {
  const values = new Map();
  return {
    getItem: (key) => values.has(key) ? values.get(key) : null,
    setItem: (key, value) => values.set(key, value),
    removeItem: (key) => values.delete(key),
  };
}

test('progress status survives store recreation and reports known and review counts', () => {
  const storage = memoryStorage();
  const first = createProgressStore(storage);
  first.setStatus('q-1', 'known');
  first.setStatus('q-2', 'review');
  const second = createProgressStore(storage);
  assert.equal(second.getStatus('q-1'), 'known');
  assert.equal(second.getStatus('q-2'), 'review');
  assert.deepEqual(second.getStats(), { known: 1, review: 1, total: 2 });
});

test('invalid progress status is rejected without corrupting saved progress', () => {
  const storage = memoryStorage();
  const store = createProgressStore(storage);
  assert.throws(() => store.setStatus('q-1', 'maybe'), /estado inválido/i);
  assert.equal(store.getStatus('q-1'), null);
});
