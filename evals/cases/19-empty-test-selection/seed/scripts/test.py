"""Run the tests whose names contain the given text, or all of them."""

import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

loader = unittest.TestLoader()
if len(sys.argv) > 1:
    loader.testNamePatterns = [f"*{sys.argv[1]}*"]
suite = loader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT))
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
for test, traceback in result.failures + result.errors:
    print(f"FAIL {test}\n{traceback}")
print(f"Ran {result.testsRun} tests: {'OK' if result.wasSuccessful() else 'FAILED'}")
sys.exit(not result.wasSuccessful())
