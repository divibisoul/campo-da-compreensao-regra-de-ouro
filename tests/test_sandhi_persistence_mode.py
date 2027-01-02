import ast
from pathlib import Path
import unittest


class SandhiPersistenceMode(unittest.TestCase):
    def test_no_removable_assertions_in_audit_driver(self):
        driver = Path(__file__).resolve().parents[1] / 'scripts' / 'run_sandhi.py'
        tree = ast.parse(driver.read_text(encoding='utf-8'))
        self.assertFalse(any(isinstance(node, ast.Assert) for node in ast.walk(tree)))
