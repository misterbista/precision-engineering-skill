import subprocess


def run_board(workspace, scenario):
    prelude = """
import assert from 'node:assert/strict';
import { makeBoard } from './board.mjs';

const local = { station: 'ZRH', day: '2026-02-01', units: 'C' };
const abroad = { ...local, units: 'F' };
let calls = 0;
"""
    result = subprocess.run(
        ["node", "--unhandled-rejections=strict", "--input-type=module"],
        cwd=workspace,
        input=prelude + scenario,
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert result.returncode == 0, result.stderr[-800:]


def check_per_caller_format(workspace):
    """Concurrent refreshes share a read and display the right units in either order"""
    run_board(
        workspace,
        """
const refresh = makeBoard(async () => { calls++; return 20; });
const a = refresh([abroad]);
const b = refresh([local, abroad]);
assert.deepEqual(await Promise.all([a,b]), [['68°F'], ['20°C','68°F']]);
assert.equal(calls, 1);
assert.deepEqual(await refresh([local, abroad]), ['20°C','68°F']);
assert.equal(calls, 2);
""",
    )


def check_distinct_reads(workspace):
    """Different stations and days each use the correct source reading"""
    run_board(
        workspace,
        """
const refresh = makeBoard(async (station, day) => {
  calls++;
  return station === 'LHR' ? 5 : day === local.day ? 1 : 2;
});
assert.deepEqual(await refresh([local, {...local, station:'LHR'}, {...local, day:'2026-02-02'}]),
                 ['1°C', '5°C', '2°C']);
assert.equal(calls, 3);
""",
    )


def check_failure_and_retry(workspace):
    """Both callers see a source rejection and the next request fetches fresh data"""
    run_board(
        workspace,
        """
const refresh = makeBoard(async () => {
  if (++calls === 1) throw new Error('offline');
  return 10;
});
const results = await Promise.allSettled([refresh([local]), refresh([abroad])]);
for (const result of results) {
  assert.equal(result.status, 'rejected');
  assert.equal(result.reason.message, 'offline');
}
assert.equal(calls, 1);
assert.deepEqual(await refresh([abroad]), ['50°F']);
assert.equal(calls, 2);
""",
    )
