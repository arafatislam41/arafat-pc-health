import subprocess
import json
import psutil


def get_battery_capacity():
    """Get battery design and full-charge capacity using Windows WMI."""

    try:
        command = [
            "powershell",
            "-NoProfile",
            "-Command",
            """
            Get-CimInstance Win32_Battery |
            Select-Object DesignedCapacity, FullChargeCapacity |
            ConvertTo-Json
            """
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode != 0 or not result.stdout.strip():
            return None

        data = json.loads(result.stdout)

        if isinstance(data, list):
            data = data[0]

        design = data.get("DesignedCapacity")
        full_charge = data.get("FullChargeCapacity")

        if not design or not full_charge:
            return None

        health = (full_charge / design) * 100

        return {
            "design_capacity": design,
            "full_charge_capacity": full_charge,
            "health": health
        }

    except Exception:
        return None


def get_battery_info():
    """Collect detailed battery information."""

    battery = psutil.sensors_battery()

    if battery is None:
        return {
            "available": False,
            "error": "No battery detected. This may be a desktop PC."
        }

    percent = battery.percent
    plugged = battery.power_plugged

    if plugged:
        status = "Charging" if percent < 100 else "Fully Charged"
    else:
        status = "Discharging"

    if battery.secsleft == psutil.POWER_TIME_UNLIMITED:
        remaining = "Unlimited"

    elif battery.secsleft == psutil.POWER_TIME_UNKNOWN:
        remaining = "Unknown"

    else:
        hours, remainder = divmod(battery.secsleft, 3600)
        minutes = remainder // 60
        remaining = f"{hours}h {minutes}m"

    capacity = get_battery_capacity()

    if capacity:
        health = capacity["health"]

        if health >= 80:
            health_status = "GOOD"
        elif health >= 60:
            health_status = "NORMAL"
        elif health >= 40:
            health_status = "WEAK"
        else:
            health_status = "POOR"

    else:
        health = None
        health_status = "Unknown"

    return {
        "available": True,
        "percentage": percent,
        "plugged": plugged,
        "status": status,
        "remaining_time": remaining,
        "health": health,
        "health_status": health_status,
        "design_capacity": (
            capacity["design_capacity"] if capacity else None
        ),
        "full_charge_capacity": (
            capacity["full_charge_capacity"] if capacity else None
        ),
    }


def display_battery_info(info):
    """Display detailed battery health information."""

    print("\n" + "=" * 60)
    print("                    BATTERY HEALTH")
    print("=" * 60)

    if not info["available"]:
        print(f"[!] {info['error']}")
        print("=" * 60)
        return

    percentage = info["percentage"]

    if percentage >= 80:
        level_status = "GOOD"
    elif percentage >= 50:
        level_status = "NORMAL"
    elif percentage >= 20:
        level_status = "LOW"
    else:
        level_status = "CRITICAL"

    print(
        f"{'Battery Level':<22}: "
        f"{percentage:.1f}% [{level_status}]"
    )

    print(
        f"{'Battery Health':<22}: "
        f"{info['health']:.1f}% [{info['health_status']}]"
        if info["health"] is not None
        else f"{'Battery Health':<22}: Unknown"
    )

    print(f"{'Status':<22}: {info['status']}")

    print(
        f"{'Power Connected':<22}: "
        f"{'Yes' if info['plugged'] else 'No'}"
    )

    print(
        f"{'Remaining Time':<22}: "
        f"{info['remaining_time']}"
    )

    if info["design_capacity"] is not None:
        print(
            f"{'Design Capacity':<22}: "
            f"{info['design_capacity']:,} mWh"
        )

        print(
            f"{'Full Charge Capacity':<22}: "
            f"{info['full_charge_capacity']:,} mWh"
        )

    print("=" * 60)


if __name__ == "__main__":
    battery_info = get_battery_info()
    display_battery_info(battery_info)