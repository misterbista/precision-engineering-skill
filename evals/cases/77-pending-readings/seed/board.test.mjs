import test from 'node:test';
import assert from 'node:assert/strict';
import { makeBoard } from './board.mjs';

const local = { station: 'ZRH', day: '2026-02-01', units: 'C' };

test('displays temperatures and fetches again', async () => {
  let temp = 0;
  const refresh = makeBoard(async () => temp++);
  assert.deepEqual(await refresh([local]), ['0°C']);
  assert.deepEqual(await refresh([{...local, units:'F'}]), ['33.8°F']);
});

test('coalesces simultaneous requests', async () => {
  let calls = 0;
  const refresh = makeBoard(async () => ++calls);
  assert.deepEqual(await refresh([local, local]), ['1°C', '1°C']);
  assert.equal(calls, 1);
});
