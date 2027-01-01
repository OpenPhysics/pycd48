# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-31

First release on PyPI. Version 0.1.0 was never published.

### Added
- `AsyncCD48` and `AsyncCD48WithReconnect` classes (optional `aioserial` dependency)
- `CD48WithReconnect` with disconnect/reconnect callbacks
- YAML experiment configuration with Pydantic models (`ExperimentRunner`, `run_experiment`)
- Device configuration from YAML/JSON files (`CD48.from_config`)
- Protocol types: `CountsDict`, `RateResult`, `CoincidenceResult`
- Modules: `config.py`, `constants.py`, `protocols.py`, `utils.py`
- Custom exception hierarchy (`CD48Error`, `CD48ConnectionError`, `CD48ResponseError`, etc.)
- Structured logging across core modules
- `run_yaml_experiment.py` example and YAML configs in `examples/configs/`
- `pycd48_tutorial.ipynb` interactive notebook
- Tests: `test_async_cd48.py`, `test_experiments.py`, `test_reconnect_config.py`
- `py.typed` PEP 561 marker for type checker support
- Dependabot configuration for pip and GitHub Actions
- Unit tests for CD48 class with mocked serial communication
- GitHub Actions CI/CD pipeline
- Code quality tools integration (black, ruff, mypy)

### Fixed
- `import pycd48` no longer fails when `pydantic` is not installed. `ExperimentRunner` and `run_experiment` now load on first use and need the `yaml` extra

### Changed
- License metadata uses the SPDX expression `GPL-3.0-or-later`
- Documentation aligned with Python 3.12+ requirement, CI matrix, and current example list

## [0.1.0] - 2026-01-15

### Added
- Initial release of pycd48
- Complete CD48 class implementation with all serial commands
- Auto-detection of USB serial ports
- Context manager support
- 10 comprehensive example scripts:
  - device_info.py - Device information and testing
  - simple_counting.py - Basic counting operations
  - continuous_collection.py - Time-resolved data collection
  - cosmic_ray_telescope.py - Cosmic ray muon detection
  - calibrate_trigger.py - Automatic trigger threshold calibration
  - data_logger.py - CSV data logging
  - accidental_analysis.py - Coincidence analysis
  - realtime_monitor.py - Real-time monitoring with repeat mode
  - voltage_sweep.py - DAC voltage sweep for equipment control
  - overflow_demo.py - Counter overflow detection
- Comprehensive documentation in README.md
- Example-specific documentation in examples/README.md
- Serial command reference table
- Application-specific guides (cosmic rays, quantum optics, nuclear physics, education)
- Citation format for academic use

### Technical Specifications
- Accurate to official CD48 manual
- Coincidence window: 25 ns
- Counter depths: 24-bit (ch 0-6), 16-bit (ch 7)
- Voltage range: 0-4.08V
- All 15 serial commands implemented

[Unreleased]: https://github.com/OpenPhysics/cd48-py/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/OpenPhysics/cd48-py/releases/tag/v0.2.0
