"""The lean skills must keep every eval fact that is meant to live in them (evals/coverage.py)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("coverage", Path(__file__).resolve().parents[1] / "evals/coverage.py")
coverage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(coverage)


def test_no_skill_gaps():
    assert coverage.skill_gaps() == []
