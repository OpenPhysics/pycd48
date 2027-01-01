# CD48 YAML Experiment Configurations

This directory contains example YAML configuration files for common CD48 experiments. Using YAML configs provides:

- **Better reproducibility**: Share exact experiment parameters
- **Easier collaboration**: Non-programmers can modify experiment settings
- **Version control**: Track changes to experimental setups

## Quick Start

Run the commands and Python examples on this page from the root of the `cd48-py` repository. All paths in them are relative to that directory.

### Install YAML support

YAML experiments require both PyYAML and Pydantic. Install them with the `yaml` extra:

```bash
uv sync --extra yaml
# or
pip install -e ".[yaml]"
```

To add them to an existing install:

```bash
pip install pyyaml pydantic
```

### Run an experiment

```bash
python examples/run_yaml_experiment.py examples/configs/simple_coincidence.yaml
```

Or in Python:

```python
from pycd48 import run_experiment

result = run_experiment("examples/configs/simple_coincidence.yaml")
print(f"Mean true coincidence rate: {result['data']['mean_true_coincidence_rate']:.2f} Hz")
```

This example config sets `repeats` greater than 1, so `result['data']` holds summary statistics (`mean_true_coincidence_rate`, `std_true_coincidence_rate`) plus the individual results in `measurements`. With `repeats: 1`, the fields of the one measurement, such as `coincidence_rate` and `true_coincidence_rate`, are available directly in `result['data']`.

## Configuration File Structure

A YAML configuration file has four main sections:

```yaml
# Experiment metadata
name: my_experiment
description: Brief description of what this measures

# Device connection settings
connection:
  port: /dev/ttyUSB0  # Optional, auto-detect if omitted
  baudrate: 115200
  timeout: 1.0
  init_delay: 2.0

# Device configuration
settings:
  trigger_level: 0.5  # Volts
  impedance: 50ohm    # or "highz"
  dac_voltage: 2.0    # Optional DAC output

  # Channel configuration
  channels:
    "0":  # Channel number (as string)
      A: 1  # Monitor input A
      B: 0
      C: 0
      D: 0
    "4":  # A-B coincidence channel
      A: 1
      B: 1
      C: 0
      D: 0

# Experiment parameters (type-specific)
experiment:
  type: coincidence  # rate, coincidence, continuous, voltage_sweep
  duration: 60.0
  # ... type-specific parameters

# Output settings
output:
  directory: ./data
  csv: true
  json: true
```

## Experiment Types

### 1. Rate Measurement (`rate_measurement.yaml`)

Simple count rate measurement on a single channel.

**Experiment parameters:**
```yaml
experiment:
  type: rate
  channel: 0        # Channel to measure
  duration: 10.0    # Seconds per measurement
  repeats: 10       # Number of measurements
```

**Use for:**
- Quick detector checks
- Background rate measurements
- Single detector characterization

---

### 2. Coincidence Measurement (`simple_coincidence.yaml`)

Two-detector coincidence with accidental correction.

**Experiment parameters:**
```yaml
experiment:
  type: coincidence
  duration: 60.0              # Measurement duration
  singles_a_channel: 0        # Singles A channel
  singles_b_channel: 1        # Singles B channel
  coincidence_channel: 4      # A-B coincidence channel
  coincidence_window: 25.0e-9 # Coincidence window (seconds)
  repeats: 5                  # Number of measurements
```

**Use for:**
- Basic coincidence experiments
- Testing detector pairs
- Accidental coincidence analysis

---

### 3. Continuous Collection (`cosmic_ray_telescope.yaml`, `continuous_monitoring.yaml`)

Long-term continuous data collection.

**Experiment parameters:**
```yaml
experiment:
  type: continuous
  duration: 300      # Total duration (seconds)
  interval: 5        # Measurement interval (seconds)
  channels: [0, 1, 4]  # Channels to monitor
```

**Use for:**
- Cosmic ray telescope measurements
- Long-term monitoring
- Time-series analysis
- Environmental radiation monitoring

---

### 4. Voltage Sweep (`voltage_sweep.yaml`)

Automated voltage sweep using DAC output.

**Experiment parameters:**
```yaml
experiment:
  type: voltage_sweep
  voltage_min: 0.0      # Starting voltage
  voltage_max: 4.0      # Ending voltage
  voltage_steps: 20     # Number of points
  measurement_time: 5.0 # Seconds per point
  channels: [0, 1, 4]   # Channels to monitor
```

**Use for:**
- PMT high voltage optimization
- Detector characterization
- Finding optimal operating points

## Output Files

When `output` is configured, results are saved automatically:

```yaml
output:
  directory: ./data  # Output directory (created if needed)
  csv: true         # Save as CSV (easy plotting)
  json: true        # Save as JSON (full details)
```

A relative `directory` is resolved from the current working directory, so `./data` becomes `data/` in the repository root when you follow the Quick Start.

Files are named: `{experiment_name}_{timestamp}.{csv|json}`

### CSV Format

Rates are in counts per second.

**Continuous:**

One row per measurement. The `time` column is the elapsed time in seconds at the end of each measurement interval, followed by one `ch<N>_rate` column per monitored channel.

```csv
time,ch0_rate,ch1_rate,ch4_rate
5.0,1234.6,2345.6,123.4
10.0,1235.2,2344.2,124.2
...
```

**Voltage Sweep:**

One row per voltage step. The `voltage` column is the DAC voltage in volts, followed by one `ch<N>_rate` column per monitored channel.

```csv
voltage,ch0_rate,ch1_rate,ch4_rate
0.0,2.4,3.0,0.0
0.5,15.6,18.2,1.2
...
```

**Rate and Coincidence Measurements:**

These files have no header row. Each row is a field name followed by its value.

With `repeats: 1`, the file contains every field of the single measurement:

- `rate`: `counts`, `duration`, `rate`, `channel`
- `coincidence`: `singles_a`, `singles_b`, `coincidences`, `duration`, `rate_a`, `rate_b`, `coincidence_rate`, `accidental_rate`, `true_coincidence_rate`

```csv
counts,12345
duration,10.0
rate,1234.5
channel,0
```

With `repeats` greater than 1, the file contains only the summary fields:

- `rate`: `channel`, `duration`, `repeats`, `mean_rate`, `std_rate`
- `coincidence`: `duration`, `repeats`, `mean_true_coincidence_rate`, `std_true_coincidence_rate`

```csv
channel,0
duration,10.0
repeats,10
mean_rate,1234.56
std_rate,12.34
```

The individual `measurements`, and the raw `counts` from continuous and voltage sweep experiments, are saved only in the JSON output.

### JSON Format

Complete experiment record including:
- Full configuration
- All measurement data
- Metadata (timestamp, type, etc.)

## Further Reading

- See `examples/run_yaml_experiment.py` for programmatic usage
- Main documentation: `README.md` in the repository root
- API reference: Use `help(pycd48.run_experiment)` in Python
