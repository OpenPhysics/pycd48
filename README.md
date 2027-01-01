# pycd48 - Python Interface for CD48 Coincidence Counter

[![PyPI](https://img.shields.io/pypi/v/pycd48.svg)](https://pypi.org/project/pycd48/)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

A comprehensive Python library for controlling the [Red Dog Physics CD48 Coincidence Counter](https://www.reddogphysics.com/cd48.html) via USB serial interface.

## Overview

The **CD48** is a professional 4-channel coincidence counter designed for advanced physics experiments including:
- 🌌 **Cosmic ray detection** and muon lifetime measurements
- 🔬 **Quantum optics** experiments (entanglement, Bell inequalities)
- ⚛️ **Nuclear physics** and particle detection
- 📊 **Multi-detector correlation** studies

This library provides a simple, Pythonic interface to control the device, configure channels, acquire data, and perform sophisticated analysis.

## Features

- 🚀 **Simple Python API** for all CD48 commands
- 🔌 **Auto-detection** of USB serial port
- 🛡️ **Context manager** support for clean resource management
- ⚙️ **Flexible channel configuration** for singles and multi-fold coincidences
- 📊 **Built-in data analysis** tools (statistics, accidental corrections)
- 📈 **Visualization support** with matplotlib integration
- 💾 **Data logging** to CSV and other formats
- 📚 **Comprehensive examples** for various physics experiments
- 🔧 **Hardware control** (trigger levels, impedance, DAC output)
- 🔍 **Full type annotations** for enhanced IDE support and type safety

## Installation

### Prerequisites

- Python 3.12 or higher
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- USB serial drivers (usually pre-installed on modern systems)

### Install uv (recommended)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Install from PyPI

```bash
# In a uv project
uv add pycd48

# Or with pip, in a virtual environment
pip install pycd48
```

Optional extras: `pycd48[yaml]` for YAML experiments, `pycd48[async]` for the `async`/`await` classes, and `pycd48[all]` for both.

### Install from source

Use this to run the examples or change the library.


```bash
git clone https://github.com/OpenPhysics/cd48-py.git
cd cd48-py

# Using uv (recommended - automatically creates virtual environment)
uv sync

# Or using pip (requires manual virtual environment)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e .
```

## Quick Start

```python
from pycd48 import CD48
import time

# Connect to CD48 (auto-detects port)
with CD48() as cd48:
    # Configure channel 0 to count singles on input A
    cd48.set_channel(0, A=1, B=0, C=0, D=0)

    # Configure channel 4 to count A-B coincidences
    cd48.set_channel(4, A=1, B=1, C=0, D=0)

    # Set trigger level to 0.5V
    cd48.set_trigger_level(0.5)

    # Set 50 Ohm input impedance
    cd48.set_impedance_50ohm()

    # Clear counters and count for 10 seconds
    cd48.clear_counts()
    time.sleep(10)

    # Read results
    data = cd48.get_counts(human_readable=False)
    print(f"Channel A: {data['counts'][0]} counts")
    print(f"A-B coincidences: {data['counts'][4]} counts")
```

## YAML Configuration Support

For better reproducibility and easier collaboration, you can configure experiments using YAML files:

```bash
# Install YAML support (from source)
uv sync --extra yaml  # or: pip install -e ".[yaml]"

# Run an experiment from a YAML config
python examples/run_yaml_experiment.py examples/configs/simple_coincidence.yaml
```

Or in Python:

```python
from pycd48 import run_experiment

result = run_experiment("examples/configs/simple_coincidence.yaml")
print(f"Mean true coincidence rate: {result['data']['mean_true_coincidence_rate']:.2f} Hz")
```

This example config sets `repeats` greater than 1, so `result['data']` holds summary statistics plus the individual results in `measurements`. With `repeats: 1`, the fields of the one measurement, such as `coincidence_rate` and `true_coincidence_rate`, are available directly in `result['data']`.

### Example YAML Configuration

```yaml
name: simple_coincidence
description: Basic two-detector coincidence measurement

# Device connection and settings
connection:
  baudrate: 115200
  timeout: 1.0

settings:
  trigger_level: 0.5  # volts
  impedance: 50ohm
  channels:
    "0": {A: 1, B: 0, C: 0, D: 0}  # Singles A
    "1": {A: 0, B: 1, C: 0, D: 0}  # Singles B
    "4": {A: 1, B: 1, C: 0, D: 0}  # A-B coincidences

# Experiment parameters
experiment:
  type: coincidence
  duration: 60.0
  singles_a_channel: 0
  singles_b_channel: 1
  coincidence_channel: 4
  repeats: 5

# Output settings
output:
  directory: ./data
  csv: true
  json: true
```

### Benefits

- ✅ **Reproducible**: Share exact experimental parameters
- ✅ **Version Control**: Track configuration changes in git
- ✅ **Accessible**: Non-programmers can modify settings
- ✅ **Self-documenting**: YAML configs are easy to read and understand
- ✅ **Validated**: Pydantic 2.x provides runtime validation with clear error messages

### Supported Experiment Types

1. **`rate`** - Single channel rate measurements
2. **`coincidence`** - Two-detector coincidence with accidental correction
3. **`continuous`** - Long-term continuous data collection
4. **`voltage_sweep`** - Automated DAC voltage sweep

See [examples/configs/README.md](https://github.com/OpenPhysics/cd48-py/blob/main/examples/configs/README.md) for detailed documentation and more examples.

## Hardware Setup

The CD48 connects via USB and appears as a virtual COM port. The device uses:
- **Baudrate**: 115200 (default)
- **Data bits**: 8
- **Parity**: None
- **Stop bits**: 1

### Linux Permissions

On Linux, you may need to add your user to the `dialout` group:

```bash
sudo usermod -a -G dialout $USER
```

Then log out and log back in for the change to take effect.

## CD48 Class Reference

### Connection

```python
CD48(port=None, baudrate=115200, timeout=1.0, init_delay=None, strict_mode=False)
```

- `port`: Serial port name (auto-detects if None)
- `baudrate`: Communication speed (default: 115200)
- `timeout`: Read timeout in seconds
- `init_delay`: Device initialization delay in seconds (set to 0 to skip when reconnecting)
- `strict_mode`: Validate device responses more thoroughly and raise `CD48ResponseError` on unexpected ones

`CD48.from_config(path)` builds a connected instance from a YAML/JSON device configuration.

### Methods

#### Configuration

- **`set_channel(channel, A, B, C, D)`**: Configure counter channel
  - `channel`: Counter number (0-7)
  - `A, B, C, D`: Input enables (0 or 1)
  - Example: `set_channel(4, A=1, B=1, C=0, D=0)` configures counter 4 for A-B coincidences

- **`set_trigger_level(voltage)`**: Set trigger threshold
  - `voltage`: Threshold voltage (0.0 to 4.08V)

- **`set_impedance_50ohm()`**: Set inputs to 50Ω impedance

- **`set_impedance_highz()`**: Set inputs to high-Z impedance

- **`set_dac_voltage(voltage)`**: Set DAC output voltage
  - `voltage`: Output voltage (0.0 to 4.08V)

#### Data Acquisition

- **`get_counts(human_readable=True)`**: Read current counts
  - Returns formatted string if `human_readable=True`
  - Returns dict with `counts` list and `overflow` flag if `False`

- **`read_and_clear_counts(human_readable=True)`**: Read counts and reset the counters in one step

- **`clear_counts()`**: Clear all counters (reads and resets)

- **`measure_rate(channel=0, duration=1.0)`**: Count on one channel for `duration` seconds and return a `RateResult`

- **`measure_coincidence_rate(duration=1.0, singles_a_channel=0, singles_b_channel=1, coincidence_channel=4, coincidence_window=...)`**: Measure a coincidence rate with accidental correction and return a `CoincidenceResult`

- **`get_overflow()`**: Check counter overflow status
  - Returns 8-bit flag (bit n = counter n overflowed)

#### Automatic Reporting

- **`set_repeat(interval_ms)`**: Set auto-report interval
  - `interval_ms`: Reporting interval (100-65535 ms)

- **`toggle_repeat()`**: Toggle auto-reporting on/off

#### Device Information

- **`get_settings(human_readable=True)`**: Get current configuration

- **`get_version()`**: Get firmware version

- **`test_leds()`**: Test all LEDs (lights for 1 second)

- **`help()`**: Get built-in command help

#### Connection Management

- **`close()`**: Close serial connection

#### Reconnection and async

- **`CD48WithReconnect`**: `CD48` with disconnect/reconnect callbacks and `try_reconnect()`
- **`AsyncCD48`** / **`AsyncCD48WithReconnect`**: `async`/`await` versions; install the optional dependency with `pip install "pycd48[async]"`

The CD48 class supports context managers:

```python
with CD48() as cd48:
    # Use device
    pass
# Automatically closes connection
```

### Serial Command Reference

For advanced users, here are the low-level serial commands used by the CD48:

| Command | Parameters | Function | Python Method |
|---------|-----------|----------|---------------|
| `c` | None | Get counts (machine-readable) | `get_counts(human_readable=False)` |
| `C` | None | Get counts (pretty-print) | `get_counts(human_readable=True)` |
| `E` | None | Get overflow status and clear | `get_overflow()` |
| `H` | None | Display help text | `help()` |
| `L###` | 0-255 | Set trigger level (byte value) | `set_trigger_level(voltage)` |
| `p` | None | Get settings (machine-readable) | `get_settings(human_readable=False)` |
| `P` | None | Get settings (pretty-print) | `get_settings(human_readable=True)` |
| `r####` | 100-65535 | Set repeat interval (ms) | `set_repeat(interval_ms)` |
| `R` | None | Toggle repeat mode | `toggle_repeat()` |
| `S#####` | Counter+ABCD | Set channel configuration | `set_channel(ch, A, B, C, D)` |
| `T` | None | Test all LEDs | `test_leds()` |
| `v` | None | Get firmware version | `get_version()` |
| `V###` | 0-255 | Set DAC voltage (byte value) | `set_dac_voltage(voltage)` |
| `z` | None | Set 50Ω impedance | `set_impedance_50ohm()` |
| `Z` | None | Set high-Z impedance | `set_impedance_highz()` |

**Note**: Commands are sent with a carriage return (`\r`). Case matters for some commands.

## Examples

The library includes comprehensive examples for various use cases. See the [examples directory](https://github.com/OpenPhysics/cd48-py/tree/main/examples) for complete code.

### Interactive Tutorial (Jupyter Notebook) 📓

**New to pycd48? Start here!**

We provide a comprehensive Jupyter notebook tutorial that covers all major features interactively:

```bash
jupyter notebook examples/pycd48_tutorial.ipynb
```

The notebook includes:
- Step-by-step introduction to the CD48
- Device connection and configuration
- Data collection and analysis
- Real-time visualization with matplotlib
- Statistical analysis and coincidence calculations
- Advanced features (DAC control, logging, overflow detection)

This is the best way to learn the library and experiment with your CD48!

---

### Example 1: Device Information
Test connection and display device info:
```bash
python examples/device_info.py
```

### Example 2: Simple Counting
Count singles and coincidences on multiple channels:
```bash
python examples/simple_counting.py
```

### Example 3: Continuous Data Collection
Monitor and plot count rates over time with statistical analysis:
```bash
python examples/continuous_collection.py
```

### Example 4: Cosmic Ray Detection
Configure for cosmic ray telescope with multiple detectors:
```bash
python examples/cosmic_ray_telescope.py
```

### Example 5: Trigger Level Calibration
Automatically find optimal trigger threshold for your detectors:
```bash
python examples/calibrate_trigger.py
```

### Example 6: Data Logging
Log continuous data to CSV for long-term measurements:
```bash
python examples/data_logger.py
```

### Example 7: Accidental Coincidence Analysis
Detailed analysis of true vs. accidental coincidences:
```bash
python examples/accidental_analysis.py
```

### Example 8: Real-time Monitor (Repeat Mode)
Real-time monitoring using automatic repeat mode:
```bash
python examples/realtime_monitor.py
```

### Example 9: Voltage Sweep (DAC Control)
Automated voltage sweep using DAC output for equipment control:
```bash
python examples/voltage_sweep.py
```

### Example 10: Overflow Detection
Counter overflow detection and adaptive measurement:
```bash
python examples/overflow_demo.py
```

### Example 11: YAML Experiment Runner
Run reproducible experiments from YAML configuration files:
```bash
uv sync --extra yaml  # or: pip install -e ".[yaml]"
python examples/run_yaml_experiment.py examples/configs/simple_coincidence.yaml
```

See the [examples README](https://github.com/OpenPhysics/cd48-py/blob/main/examples/README.md) for detailed descriptions of each example.

## Web Interface

A browser-based interface using the Web Serial API is available in a separate repository: [cd48-ts](https://github.com/OpenPhysics/cd48-ts) (TypeScript, on npm as `@openphysics/cd48`; it supersedes the archived JavaScript `cd48-js`). It works in Chrome and Edge without installing Python.

## Common Channel Configurations

```python
# Singles counting
cd48.set_channel(0, A=1, B=0, C=0, D=0)  # Count A singles
cd48.set_channel(1, A=0, B=1, C=0, D=0)  # Count B singles

# Two-fold coincidences
cd48.set_channel(4, A=1, B=1, C=0, D=0)  # A AND B
cd48.set_channel(5, A=1, B=0, C=1, D=0)  # A AND C

# Three-fold coincidences
cd48.set_channel(7, A=1, B=1, C=1, D=0)  # A AND B AND C

# Anti-coincidence (requires external logic)
# The CD48 only does AND logic; anti-coincidence requires
# external circuitry or post-processing
```

## Timing and Coincidence Windows

The CD48 has a fixed coincidence window of approximately **25 nanoseconds** (time resolution based on edge detection). Events on selected channels must occur within this window to be counted as a coincidence.

### Accidental Coincidence Correction

Random coincidences can occur between uncorrelated sources. The expected accidental rate is:

```
R_acc = 2 × τ × R_A × R_B
```

where:
- `τ` = coincidence window (~25 ns)
- `R_A`, `R_B` = singles rates on channels A and B

See `examples/continuous_collection.py` and `examples/accidental_analysis.py` for implementation.

## Troubleshooting

### Device not found

- Verify USB connection
- Check that drivers are installed
- Try specifying port manually: `CD48(port='/dev/ttyUSB0')`

### Permission denied (Linux)

```bash
sudo usermod -a -G dialout $USER
# Log out and log back in
```

### Testing connection on Windows (PuTTY)

To verify the CD48 is working before using Python, you can test with PuTTY:

1. Install PuTTY: `winget install PuTTY.PuTTY`
2. Open PuTTY and select **Serial** (bottom left)
3. Set **Serial line** to `COM3` (or your port)
4. Set **Speed** to `115200`
5. Click **Open**
6. Type `v` and press Enter → shows firmware version
7. Type `H` and press Enter → shows help text

If you see responses, the device is working. Common commands:
- `v` - Version
- `H` - Help
- `C` - Current counts
- `T` - Test LEDs (all light up for 1 second)

### WSL2 users

USB devices don't pass through to WSL2 automatically. The **recommended approach** is to use Windows Python:

```bash
# Install pycd48 on Windows Python
py -m pip install -e /path/to/cd48-py

# Run your script with Windows Python
py your_script.py
```

The repository includes a `winpy` helper script that wraps Windows Python for convenience:
```bash
./winpy your_script.py
```

**Why not USB/IP?** While `usbipd-win` can attach USB devices to WSL2, it does not work reliably with the CD48. The Cypress CDC ACM serial interface experiences connection reset errors when accessed from WSL2 via USB/IP, causing timeouts during serial communication. Windows Python avoids this by communicating directly with the COM port.

### No data / zero counts

- Check trigger level (try different values)
- Verify input impedance setting matches your source
- Check that channels are configured correctly
- Ensure input signals are connected

### Counter overflow

- Reduce measurement interval
- Use higher sample rate to prevent overflow
- Check overflow status with `get_overflow()`

## Technical Specifications

- **Input channels**: 4 (A, B, C, D) BNC connectors
- **Counters**: 8 independently configurable
  - Counters 0-6: 24-bit (max count: 16,777,215)
  - Counter 7: 16-bit (max count: 65,535)
- **Coincidence window**: ~25 ns (edge detection based, tested <±30 ns)
- **Time resolution**: Typically 25 nanoseconds
- **Trigger threshold**: 0-4.08V (8-bit: 0-255), adjustable
- **DAC output**: 0-4.08V (8-bit: 0-255), for experiment control
- **Input impedance**: 50Ω or High-Z (selectable)
- **Interface**: USB virtual COM port (Cypress PSoC5)
- **Baudrate**: 115200
- **LED indicators**: Input activity, counter activity, overflow, communications, data status
- **Configuration persistence**: Settings saved across power cycles

## License

GNU General Public License v3.0 - see LICENSE file for details

## Development

Install development dependencies:
```bash
uv sync --extra dev
```

**Running Tests:**
```bash
uv run pytest tests/
```

**Type Checking:**
```bash
uv run mypy pycd48/ --ignore-missing-imports
```

**Code Formatting:**
```bash
uv run black pycd48/ tests/
uv run ruff check pycd48/ tests/
```

**Pre-commit Hooks:**
```bash
uv run pre-commit install
```

**Code Quality:**

The project uses:
- Python 3.12+ with modern type syntax (`X | None`, `list[int]`)
- Full type annotations (PEP 484) with TypedDict and Pydantic models
- Function overloads for precise type inference
- Pydantic 2.x with discriminated unions and custom validators
- Mypy for static type checking
- Black for code formatting
- Ruff for linting

## Use Cases

### Cosmic Ray Detection
The CD48 is ideal for cosmic ray experiments:
- Measure muon flux rates at different altitudes
- Build multi-detector telescopes for directional measurements
- Study cosmic ray correlations and timing

### Quantum Optics
Perfect for quantum mechanics experiments:
- Photon coincidence counting for entangled photon pairs
- Bell inequality tests
- Quantum key distribution (QKD) demonstrations

### Nuclear and Particle Physics
Professional-grade counting for radiation detection:
- Gamma-gamma coincidence spectroscopy
- Beta-gamma correlation measurements
- Multi-detector nuclear decay studies

### Educational Laboratories
Excellent for teaching advanced physics concepts:
- Statistical analysis of random processes
- Coincidence timing and correlation
- Data acquisition and analysis techniques

## Links and Resources

- 🏢 [Red Dog Physics](https://www.reddogphysics.com/) - Manufacturer
- 📦 [CD48 Product Page](https://www.reddogphysics.com/cd48.html) - Official hardware documentation
- 💻 [GitHub Repository](https://github.com/OpenPhysics/cd48-py) - Source code and issues
- 📖 [API Documentation](https://github.com/OpenPhysics/cd48-py#cd48-class-reference) - Complete API reference

## Citation

If you use this library in your research, please cite:

```bibtex
@software{pycd48,
  title = {pycd48: Python Interface for CD48 Coincidence Counter},
  author = {OpenPhysics Contributors},
  year = {2026},
  url = {https://github.com/OpenPhysics/cd48-py},
  note = {Python library for Red Dog Physics CD48}
}
```

## Acknowledgments

This library is based on the CD48 USB command protocol developed by [Red Dog Physics](https://www.reddogphysics.com/). The CD48 hardware is designed and manufactured by Red Dog Physics. For hardware specifications, manuals, and purchasing information, visit the [official CD48 product page](https://www.reddogphysics.com/cd48.html).
