import test from 'node:test';
import assert from 'node:assert/strict';
import { createInterruptionsModel } from '../assets/js/simulators/interruptions-model.js';

test('level detection sees the second controller while the shared INT line stays high', () => {
  const model = createInterruptionsModel('level');
  model.request('A');
  assert.deepEqual(model.detect().controllers, ['A']);
  model.request('B');
  model.acknowledge('A');
  const detection = model.detect();
  assert.deepEqual(detection.controllers, ['B']);
  assert.equal(model.getState().line, true);
});

test('edge detection does not create a second edge when B requests while INT is already high', () => {
  const model = createInterruptionsModel('edge');
  model.request('A');
  assert.deepEqual(model.detect().controllers, ['A']);
  model.request('B');
  model.acknowledge('A');
  assert.equal(model.detect().detected, false);
  assert.deepEqual(model.getState().pending, ['B']);
  assert.equal(model.getState().line, true);
});

test('polling controller status finds a pending request that had no new edge', () => {
  const model = createInterruptionsModel('edge');
  model.request('A');
  model.detect();
  model.request('B');
  model.acknowledge('A');
  assert.deepEqual(model.poll().controllers, ['B']);
  model.acknowledge('B');
  assert.equal(model.getState().line, false);
});

test('a new edge can be detected after the shared line returns to zero', () => {
  const model = createInterruptionsModel('edge');
  model.request('A');
  assert.equal(model.detect().detected, true);
  model.acknowledge('A');
  assert.equal(model.getState().line, false);
  model.request('B');
  assert.deepEqual(model.detect().controllers, ['B']);
});
