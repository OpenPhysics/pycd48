"""The package must import with only its required dependencies installed."""

import subprocess
import sys

import pytest

BLOCK_EXTRAS = """
import sys
for name in ("pydantic", "yaml", "aioserial"):
    sys.modules[name] = None
"""


def run_without_extras(code: str) -> subprocess.CompletedProcess[str]:
    """Run code in a new interpreter where the optional packages cannot be imported."""
    return subprocess.run(
        [sys.executable, "-c", BLOCK_EXTRAS + code],
        capture_output=True,
        text=True,
        check=False,
    )


def test_import_without_extras() -> None:
    result = run_without_extras("from pycd48 import *\nprint(CD48.__name__)")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "CD48"


@pytest.mark.parametrize("name", ["ExperimentRunner", "run_experiment"])
def test_experiments_name_the_missing_extra(name: str) -> None:
    result = run_without_extras(f"from pycd48 import {name}")
    assert result.returncode != 0
    assert "pycd48[yaml]" in result.stderr


@pytest.mark.parametrize(
    "name", ["ExperimentRunner", "run_experiment", "AsyncCD48", "AsyncCD48WithReconnect"]
)
def test_lazy_names_load_with_extras(name: str) -> None:
    import pycd48

    assert getattr(pycd48, name).__name__ == name
