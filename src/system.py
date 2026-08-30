import platform
import socket
import sys
import os
from datetime import datetime


def get_system_info():
    """Collect detailed system information."""

    return {
        "computer_name": socket.gethostname(),
        "operating_system": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "cpu_cores": os.cpu_count(),
        "python_version": sys.version.split()[0],
        "boot_time": get_boot_time(),
    }


def get_boot_time():
    """Get system boot time."""

    try:
        if platform.system() == "Windows":
            import subprocess

            result = subprocess.run(
                [
                    "powershell",
                    "-Command",
                    "(Get-CimInstance Win32_OperatingSystem).LastBootUpTime"
                ],
                capture_output=True,
                text=True,
                timeout=5
            )

            boot_time = result.stdout.strip()

            if boot_time:
                return boot_time

        return "Unknown"

    except Exception:
        return "Unknown"


def display_system_info(info):
    """Display system information."""

    print("\n" + "=" * 60)
    print("                    SYSTEM INFORMATION")
    print("=" * 60)

    print(f"{'Computer Name':<22}: {info['computer_name']}")
    print(f"{'Operating System':<22}: {info['operating_system']}")
    print(f"{'OS Release':<22}: {info['os_release']}")
    print(f"{'Architecture':<22}: {info['architecture']}")
    print(f"{'Processor':<22}: {info['processor']}")
    print(f"{'CPU Cores':<22}: {info['cpu_cores']}")
    print(f"{'Python Version':<22}: {info['python_version']}")
    print(f"{'Boot Time':<22}: {info['boot_time']}")

    print("=" * 60)


if __name__ == "__main__":
    system_info = get_system_info()
    display_system_info(system_info)