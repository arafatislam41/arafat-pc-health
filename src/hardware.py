import platform
import subprocess
import psutil


def get_cpu_temperature():
    """Try to read CPU temperature."""

    try:
        temperatures = psutil.sensors_temperatures()

        if not temperatures:
            return None

        for entries in temperatures.values():
            for entry in entries:
                if entry.current is not None:
                    return float(entry.current)

    except Exception:
        pass

    return None


def get_cpu_frequency():
    """Return current CPU frequency in MHz."""

    try:
        frequency = psutil.cpu_freq()

        if frequency:
            return {
                "current": frequency.current,
                "min": frequency.min,
                "max": frequency.max
            }

    except Exception:
        pass

    return None


def get_gpu_info():
    """Get GPU information on Windows."""

    try:
        command = [
            "powershell",
            "-NoProfile",
            "-Command",
            """
            Get-CimInstance Win32_VideoController |
            Select-Object Name, DriverVersion, AdapterRAM |
            ConvertTo-Json
            """
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode != 0:
            return []

        import json

        if not result.stdout.strip():
            return []

        data = json.loads(result.stdout)

        if isinstance(data, dict):
            data = [data]

        gpus = []

        for gpu in data:
            ram = gpu.get("AdapterRAM")

            if ram:
                ram_gb = ram / (1024 ** 3)
            else:
                ram_gb = None

            gpus.append({
                "name": gpu.get("Name", "Unknown"),
                "driver": gpu.get("DriverVersion", "Unknown"),
                "vram_gb": ram_gb
            })

        return gpus

    except Exception:
        return []


def get_hardware_info():
    """Collect hardware information."""

    cpu_frequency = get_cpu_frequency()
    temperature = get_cpu_temperature()
    gpus = get_gpu_info()

    return {
        "cpu_name": platform.processor(),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True),
        "cpu_frequency": cpu_frequency,
        "cpu_temperature": temperature,
        "gpus": gpus
    }


def display_hardware_info(info):
    """Display hardware information."""

    print("\n" + "=" * 60)
    print("                    HARDWARE")
    print("=" * 60)

    print(
        f"{'CPU':<22}: "
        f"{info['cpu_name']}"
    )

    print(
        f"{'Physical Cores':<22}: "
        f"{info['physical_cores']}"
    )

    print(
        f"{'Logical Cores':<22}: "
        f"{info['logical_cores']}"
    )

    frequency = info["cpu_frequency"]

    if frequency:
        print(
            f"{'CPU Frequency':<22}: "
            f"{frequency['current']:.0f} MHz"
        )

        if frequency["max"]:
            print(
                f"{'Max Frequency':<22}: "
                f"{frequency['max']:.0f} MHz"
            )
    else:
        print(f"{'CPU Frequency':<22}: Unknown")

    temperature = info["cpu_temperature"]

    if temperature is not None:

        if temperature >= 90:
            status = "CRITICAL"
        elif temperature >= 80:
            status = "HIGH"
        elif temperature >= 70:
            status = "WARNING"
        else:
            status = "GOOD"

        print(
            f"{'CPU Temperature':<22}: "
            f"{temperature:.1f}°C [{status}]"
        )

    else:
        print(
            f"{'CPU Temperature':<22}: "
            "Unavailable"
        )

    print("\nGPU:")

    if info["gpus"]:

        for index, gpu in enumerate(
            info["gpus"],
            start=1
        ):
            print(
                f"  GPU {index:<3}: "
                f"{gpu['name']}"
            )

            print(
                f"  Driver: "
                f"{gpu['driver']}"
            )

            if gpu["vram_gb"]:
                print(
                    f"  VRAM  : "
                    f"{gpu['vram_gb']:.2f} GB"
                )

    else:
        print("  No GPU information available.")

    print("=" * 60)


if __name__ == "__main__":
    info = get_hardware_info()
    display_hardware_info(info)