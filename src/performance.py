import psutil


def get_performance_info():
    """Collect CPU, RAM, and disk usage information."""

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return {
        "cpu_usage": cpu_usage,
        "ram_usage": memory.percent,
        "ram_total_gb": memory.total / (1024 ** 3),
        "ram_available_gb": memory.available / (1024 ** 3),
        "disk_usage": disk.percent,
        "disk_total_gb": disk.total / (1024 ** 3),
        "disk_free_gb": disk.free / (1024 ** 3),
    }


def get_status(percentage):
    """Return a basic status based on usage percentage."""

    if percentage < 70:
        return "GOOD"
    elif percentage < 85:
        return "WARNING"
    else:
        return "HIGH"


def display_performance_info(info):
    """Display performance information."""

    print("\n" + "=" * 60)
    print("                    PERFORMANCE")
    print("=" * 60)

    cpu_status = get_status(info["cpu_usage"])
    ram_status = get_status(info["ram_usage"])
    disk_status = get_status(info["disk_usage"])

    print(
        f"{'CPU Usage':<22}: "
        f"{info['cpu_usage']:.1f}% [{cpu_status}]"
    )

    print(
        f"{'RAM Usage':<22}: "
        f"{info['ram_usage']:.1f}% [{ram_status}]"
    )

    print(
        f"{'RAM Total':<22}: "
        f"{info['ram_total_gb']:.2f} GB"
    )

    print(
        f"{'RAM Available':<22}: "
        f"{info['ram_available_gb']:.2f} GB"
    )

    print(
        f"{'Disk Usage':<22}: "
        f"{info['disk_usage']:.1f}% [{disk_status}]"
    )

    print(
        f"{'Disk Total':<22}: "
        f"{info['disk_total_gb']:.2f} GB"
    )

    print(
        f"{'Disk Free':<22}: "
        f"{info['disk_free_gb']:.2f} GB"
    )

    print("=" * 60)


if __name__ == "__main__":
    performance_info = get_performance_info()
    display_performance_info(performance_info)