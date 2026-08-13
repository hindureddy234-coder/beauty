"""Bluetooth testing utility for the automation project."""

from __future__ import annotations

import sys
from typing import List, Tuple

try:
    from bluetooth import discover_devices, lookup_name
    BLUETOOTH_AVAILABLE = True
except ImportError:
    discover_devices = None  # type: ignore[assignment]
    lookup_name = None  # type: ignore[assignment]
    BLUETOOTH_AVAILABLE = False


def scan_bluetooth_devices(duration: int = 8, lookup_names_enabled: bool = True) -> List[Tuple[str, str]]:
    """Scan for nearby Bluetooth devices and return a list of (address, name)."""
    if not BLUETOOTH_AVAILABLE:
        raise RuntimeError(
            "PyBluez is not installed. Install it with `pip install PyBluez` "
            "and run this script with the same Python interpreter."
        )

    assert discover_devices is not None
    assert lookup_name is not None

    devices = discover_devices(duration=duration, lookup_names=False)
    device_list: List[Tuple[str, str]] = []

    for address in devices:
        name = lookup_name(address) if lookup_names_enabled else "Unknown"
        device_list.append((address, name or "Unknown"))

    return device_list


def main() -> None:
    print("Scanning for Bluetooth devices...")
    try:
        devices = scan_bluetooth_devices()
    except Exception as error:
        print(f"Bluetooth scan failed: {error}")
        sys.exit(1)

    if not devices:
        print("No Bluetooth devices found.")
        return

    print(f"Found {len(devices)} device(s):")
    for address, name in devices:
        print(f"- {name} ({address})")


if __name__ == "__main__":
    main()



python student_attendance.py