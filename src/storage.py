import json
import subprocess
import psutil


def get_storage_info():
    """Collect logical and physical storage information."""

    drives = []

    for partition in psutil.disk_partitions():

        try:
            usage = psutil.disk_usage(partition.mountpoint)

            drives.append({
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "filesystem": partition.fstype,
                "total_gb": usage.total / (1024 ** 3),
                "used_gb": usage.used / (1024 ** 3),
                "free_gb": usage.free / (1024 ** 3),
                "percent": usage.percent
            })

        except Exception:
            continue

    physical_disks = []

    try:
        command = [
            "powershell",
            "-NoProfile",
            "-Command",
            """
            Get-PhysicalDisk |
            Select-Object FriendlyName, MediaType, HealthStatus,
            OperationalStatus, Size |
            ConvertTo-Json
            """
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.stdout.strip():

            data = json.loads(result.stdout)

            if isinstance(data, dict):
                data = [data]

            for disk in data:

                size = disk.get("Size")

                physical_disks.append({
                    "name": disk.get(
                        "FriendlyName",
                        "Unknown"
                    ),
                    "media_type": disk.get(
                        "MediaType",
                        "Unknown"
                    ),
                    "health": disk.get(
                        "HealthStatus",
                        "Unknown"
                    ),
                    "status": disk.get(
                        "OperationalStatus",
                        "Unknown"
                    ),
                    "size_gb": (
                        size / (1024 ** 3)
                        if size else None
                    )
                })

    except Exception:
        pass

    return {
        "drives": drives,
        "physical_disks": physical_disks
    }


def display_storage_info(info):
    """Display storage information."""

    print("\n" + "=" * 60)
    print("                    STORAGE")
    print("=" * 60)

    print("Logical Drives:")

    for drive in info["drives"]:

        print(
            f"  {drive['mountpoint']:<6} "
            f"{drive['used_gb']:.1f}/"
            f"{drive['total_gb']:.1f} GB "
            f"({drive['percent']:.1f}%)"
        )

    print("\nPhysical Disks:")

    if info["physical_disks"]:

        for disk in info["physical_disks"]:

            size = (
                f"{disk['size_gb']:.1f} GB"
                if disk["size_gb"]
                else "Unknown"
            )

            print(
                f"  {disk['name']}"
            )

            print(
                f"    Type   : {disk['media_type']}"
            )

            print(
                f"    Size   : {size}"
            )

            print(
                f"    Health : {disk['health']}"
            )

            print(
                f"    Status : {disk['status']}"
            )

    else:
        print("  Physical disk information unavailable.")

    print("=" * 60)


if __name__ == "__main__":
    info = get_storage_info()
    display_storage_info(info)