"""Rodar na raiz do CCRO com PYTHONPATH=src:tests e testes de origem disponíveis."""
from pathlib import Path
import json, importlib, unittest
from ccro_cycle.horizon import apply_horizon_cycle
raw = json.loads(Path(__file__).with_name("prs.json").read_bytes())
names = {s for failure in raw["failures"].values() for s in failure["methods"]}
loaded = set()
suite = unittest.TestSuite()
for name in sorted({s.split(":")[0] for s in names}):
    module = importlib.import_module(name)
    for group in unittest.defaultTestLoader.loadTestsFromModule(module):
        for case in group:
            key = name + ":" + case._testMethodName
            if key in names:
                suite.addTest(case)
                loaded.add(key)
assert callable(apply_horizon_cycle)
assert names == loaded and len(names) == suite.countTestCases() == 70
r = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not r.wasSuccessful() or bool(r.skipped))
