# Automation Project

A sample automation repository structure for testing and development.

## Structure

- `automation/` — automation code modules
- `tests/` — test files and validation scripts
- `requirements.txt` — Python dependencies
- `.gitignore` — files to ignore in Git

## Bluetooth Testing

The `automation/bluetooth_test.py` script scans nearby Bluetooth devices using a compatible Bluetooth library.

### Run

```powershell
cd Github\automation_project
python automation\bluetooth_test.py
```

## Virtual Phone Simulator

The `automation/virtual_phone_simulator.py` file starts a local simulator that behaves like a Bluetooth phone connection. Use `automation/simulator_client.py` to connect and send commands.

### Run simulator

```powershell
cd Github\automation_project
python automation\virtual_phone_simulator.py
```

### Run client

```powershell
cd Github\automation_project
python automation\simulator_client.py
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

> On Windows, install `PyBluez` and ensure Bluetooth hardware is enabled if you want to run real Bluetooth scans.
