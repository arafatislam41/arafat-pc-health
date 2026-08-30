import time

from system import (
    get_system_info,
    display_system_info
)

from performance import (
    get_performance_info,
    display_performance_info
)

from battery import (
    get_battery_info,
    display_battery_info
)

from network import (
    get_network_info,
    display_network_info
)

from hardware import (
    get_hardware_info,
    display_hardware_info
)

from storage import (
    get_storage_info,
    display_storage_info
)

from processes import (
    get_process_info,
    display_process_info
)

from security import (
    get_security_info,
    display_security_info
)

from report import (
    save_json,
    save_csv
)


def calculate_health_score(
    performance,
    battery,
    network,
    hardware,
    storage,
    security
):
    """Calculate overall PC health score."""

    score = 100

    # =========================
    # CPU USAGE
    # =========================

    cpu = performance.get("cpu_usage", 0)

    if cpu >= 95:
        score -= 20
    elif cpu >= 85:
        score -= 12
    elif cpu >= 75:
        score -= 5

    # =========================
    # RAM USAGE
    # =========================

    ram = performance.get("ram_usage", 0)

    if ram >= 95:
        score -= 20
    elif ram >= 85:
        score -= 12
    elif ram >= 75:
        score -= 5

    # =========================
    # DISK USAGE
    # =========================

    disk = performance.get("disk_usage", 0)

    if disk >= 95:
        score -= 20
    elif disk >= 90:
        score -= 12
    elif disk >= 85:
        score -= 5

    # =========================
    # CPU TEMPERATURE
    # =========================

    if isinstance(hardware, dict):

        temperature = hardware.get(
            "cpu_temperature"
        )

        if isinstance(temperature, (int, float)):

            if temperature >= 95:
                score -= 15

            elif temperature >= 85:
                score -= 10

            elif temperature >= 80:
                score -= 5

    # =========================
    # BATTERY
    # =========================

    if isinstance(battery, dict):

        if battery.get("available", False):

            level = battery.get(
                "percentage",
                100
            )

            if level < 10:
                score -= 8

            elif level < 20:
                score -= 5

            elif level < 40:
                score -= 2

            health = battery.get("health")

            if isinstance(health, (int, float)):

                if health < 40:
                    score -= 5

                elif health < 60:
                    score -= 3

                elif health < 80:
                    score -= 1

    # =========================
    # INTERNET
    # =========================

    if isinstance(network, dict):

        if not network.get(
            "internet",
            True
        ):
            score -= 15

    # =========================
    # PHYSICAL DISK HEALTH
    # =========================

    if isinstance(storage, dict):

        physical_disks = storage.get(
            "physical_disks",
            []
        )

        if isinstance(
            physical_disks,
            list
        ):

            for disk_info in physical_disks:

                if not isinstance(
                    disk_info,
                    dict
                ):
                    continue

                health = str(
                    disk_info.get(
                        "health",
                        ""
                    )
                ).lower()

                if health and health not in (
                    "healthy",
                    "unknown",
                    "ok"
                ):
                    score -= 10

    # =========================
    # FIREWALL
    # =========================

    if isinstance(security, dict):

        firewall = security.get(
            "firewall"
        )

        firewall_enabled = True

        if isinstance(
            firewall,
            list
        ):

            if firewall:

                firewall_enabled = any(
                    isinstance(profile, dict)
                    and profile.get(
                        "Enabled",
                        False
                    )
                    for profile in firewall
                )

        elif isinstance(
            firewall,
            dict
        ):

            firewall_enabled = any(
                bool(value)
                for value in firewall.values()
                if isinstance(
                    value,
                    bool
                )
            )

        elif isinstance(
            firewall,
            str
        ):

            firewall_text = firewall.lower()

            if firewall_text in (
                "off",
                "disabled",
                "false",
                "inactive"
            ):
                firewall_enabled = False

        if not firewall_enabled:
            score -= 10

    return max(
        0,
        min(
            100,
            score
        )
    )


def get_health_status(score):
    """Return overall health status."""

    if score >= 90:
        return "EXCELLENT"

    if score >= 75:
        return "GOOD"

    if score >= 50:
        return "WARNING"

    return "CRITICAL"


def display_health_summary(
    score,
    status
):
    """Display overall PC health summary."""

    print("\n" + "=" * 60)
    print("                  PC HEALTH SUMMARY")
    print("=" * 60)

    print(
        f"{'Health Score':<22}: "
        f"{score}/100"
    )

    print(
        f"{'Overall Status':<22}: "
        f"{status}"
    )

    print("=" * 60)


def main():
    """Run complete PC health check."""

    print("=" * 67)
    print("                    ARAFAT PC HEALTH")
    print("                         VERSION 3.0")
    print("=" * 67)

    start_time = time.perf_counter()

    try:

        # =========================
        # SYSTEM
        # =========================

        system_info = get_system_info()

        display_system_info(
            system_info
        )

        # =========================
        # PERFORMANCE
        # =========================

        performance_info = (
            get_performance_info()
        )

        display_performance_info(
            performance_info
        )

        # =========================
        # HARDWARE
        # =========================

        hardware_info = (
            get_hardware_info()
        )

        display_hardware_info(
            hardware_info
        )

        # =========================
        # STORAGE
        # =========================

        storage_info = (
            get_storage_info()
        )

        display_storage_info(
            storage_info
        )

        # =========================
        # BATTERY
        # =========================

        battery_info = (
            get_battery_info()
        )

        display_battery_info(
            battery_info
        )

        # =========================
        # NETWORK
        # =========================

        network_info = (
            get_network_info()
        )

        display_network_info(
            network_info
        )

        # =========================
        # PROCESSES
        # =========================

        process_info = (
            get_process_info()
        )

        display_process_info(
            process_info
        )

        # =========================
        # SECURITY
        # =========================

        security_info = (
            get_security_info()
        )

        display_security_info(
            security_info
        )

        # =========================
        # HEALTH SCORE
        # =========================

        score = calculate_health_score(
            performance_info,
            battery_info,
            network_info,
            hardware_info,
            storage_info,
            security_info
        )

        status = get_health_status(
            score
        )

        display_health_summary(
            score,
            status
        )

        # =========================
        # REPORT DATA
        # =========================

        report_data = {
            "system": system_info,
            "performance": performance_info,
            "hardware": hardware_info,
            "storage": storage_info,
            "battery": battery_info,
            "network": network_info,
            "processes": process_info,
            "security": security_info,
            "health_score": score,
            "health_status": status
        }

        # =========================
        # SAVE REPORTS
        # =========================

        json_report = save_json(
            report_data
        )

        csv_report = save_csv(
            report_data
        )

        print(
            f"\n[+] JSON report: "
            f"{json_report}"
        )

        print(
            f"[+] CSV report : "
            f"{csv_report}"
        )

        # =========================
        # COMPLETION TIME
        # =========================

        elapsed = (
            time.perf_counter()
            - start_time
        )

        print(
            f"\n[+] Health check completed "
            f"in {elapsed:.2f} seconds."
        )

    except Exception as error:

        print(
            f"\n[!] Error: {error}"
        )


if __name__ == "__main__":
    main()