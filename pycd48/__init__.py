"""
pycd48 - Python interface for the CD48 Coincidence Counter

A simple library for controlling the Red Dog Physics CD48 Coincidence Counter
via USB serial interface.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version
from typing import TYPE_CHECKING

from .cd48 import (
    CD48,
    CD48ConnectionError,
    CD48Error,
    CD48OverflowError,
    CD48ParseError,
    CD48ResponseError,
    CD48WithReconnect,
    DisconnectCallback,
    ReconnectCallback,
)
from .config import CD48ConfigError
from .logging import DataLogger, log_continuous
from .protocols import CoincidenceResult, CountsDict, RateResult
from .utils import CD48DeviceNotFoundError

if TYPE_CHECKING:
    # Loaded on first use by __getattr__, because they need optional dependencies.
    from .async_cd48 import AsyncCD48 as AsyncCD48
    from .async_cd48 import AsyncCD48WithReconnect as AsyncCD48WithReconnect
    from .experiments import ExperimentRunner as ExperimentRunner
    from .experiments import run_experiment as run_experiment

try:
    __version__ = version("pycd48")
except PackageNotFoundError:
    __version__ = "0.2.0"  # Fallback for development


def _get_async_classes() -> tuple[type, type]:
    """Lazy import of async classes to avoid aioserial dependency at import time."""
    from .async_cd48 import AsyncCD48, AsyncCD48WithReconnect

    return AsyncCD48, AsyncCD48WithReconnect


__all__ = [
    # Core class
    "CD48",
    "CD48WithReconnect",
    # Exceptions
    "CD48Error",
    "CD48OverflowError",
    "CD48ParseError",
    "CD48DeviceNotFoundError",
    "CD48ConnectionError",
    "CD48ConfigError",
    "CD48ResponseError",
    # Type definitions
    "CountsDict",
    "RateResult",
    "CoincidenceResult",
    "DisconnectCallback",
    "ReconnectCallback",
    # Logging utilities
    "DataLogger",
    "log_continuous",
    # Version
    "__version__",
]


def __getattr__(name: str) -> object:
    """Load classes with optional dependencies on first use."""
    if name in ("AsyncCD48", "AsyncCD48WithReconnect"):
        from . import async_cd48

        return getattr(async_cd48, name)
    if name in ("ExperimentRunner", "run_experiment"):
        try:
            from . import experiments
        except ModuleNotFoundError as e:
            if e.name != "pydantic":
                raise
            raise ImportError(
                f"{name} needs the optional YAML dependencies. "
                'Install them with: pip install "pycd48[yaml]"'
            ) from e

        return getattr(experiments, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
