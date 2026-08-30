import psutil


def get_process_info(limit=5):
    """Get top CPU and RAM consuming processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "cpu_percent", "memory_percent"]
    ):
        try:
            info = process.info

            processes.append({
                "pid": info["pid"],
                "name": info["name"] or "Unknown",
                "cpu": info["cpu_percent"] or 0.0,
                "memory": info["memory_percent"] or 0.0
            })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied
        ):
            continue

    top_cpu = sorted(
        processes,
        key=lambda x: x["cpu"],
        reverse=True
    )[:limit]

    top_memory = sorted(
        processes,
        key=lambda x: x["memory"],
        reverse=True
    )[:limit]

    return {
        "top_cpu": top_cpu,
        "top_memory": top_memory
    }


def display_process_info(info):
    """Display process information."""

    print("\n" + "=" * 60)
    print("                  TOP PROCESSES")
    print("=" * 60)

    print("Top CPU Usage:")

    for process in info["top_cpu"]:
        print(
            f"  PID {process['pid']:<7} "
            f"{process['name']:<30} "
            f"{process['cpu']:.1f}%"
        )

    print("\nTop RAM Usage:")

    for process in info["top_memory"]:
        print(
            f"  PID {process['pid']:<7} "
            f"{process['name']:<30} "
            f"{process['memory']:.1f}%"
        )

    print("=" * 60)


if __name__ == "__main__":
    info = get_process_info()
    display_process_info(info)