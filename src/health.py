def calculate_health_score(performance, battery, network):
    """Calculate the overall PC health score."""

    score = 100

    # CPU
    if performance["cpu_usage"] >= 90:
        score -= 20
    elif performance["cpu_usage"] >= 75:
        score -= 10

    # RAM
    if performance["ram_usage"] >= 90:
        score -= 20
    elif performance["ram_usage"] >= 75:
        score -= 10

    # Disk
    if performance["disk_usage"] >= 95:
        score -= 20
    elif performance["disk_usage"] >= 85:
        score -= 10

    # Battery
    if battery["available"]:
        battery_level = battery["percentage"]

        if battery_level < 20:
            score -= 10
        elif battery_level < 40:
            score -= 5

    # Internet
    if not network["internet"]:
        score -= 15

    return max(0, score)


def get_health_status(score):
    """Return a health status based on score."""

    if score >= 90:
        return "EXCELLENT"
    elif score >= 75:
        return "GOOD"
    elif score >= 50:
        return "WARNING"
    else:
        return "CRITICAL"


def get_recommendations(performance, battery, network):
    """Generate health recommendations."""

    recommendations = []

    # CPU
    if performance["cpu_usage"] >= 90:
        recommendations.append(
            "[!] CPU usage is very high. "
            "Close unnecessary applications."
        )
    elif performance["cpu_usage"] >= 75:
        recommendations.append(
            "[!] CPU usage is elevated. "
            "Check background processes."
        )
    else:
        recommendations.append(
            "[✓] CPU usage is normal."
        )

    # RAM
    if performance["ram_usage"] >= 90:
        recommendations.append(
            "[!] RAM usage is very high. "
            "Close unnecessary applications or consider upgrading RAM."
        )
    elif performance["ram_usage"] >= 75:
        recommendations.append(
            "[!] RAM usage is elevated. "
            "Consider closing unused applications."
        )
    else:
        recommendations.append(
            "[✓] RAM usage is healthy."
        )

    # Disk
    if performance["disk_usage"] >= 95:
        recommendations.append(
            "[!] Disk space is critically low. "
            "Free up storage immediately."
        )
    elif performance["disk_usage"] >= 85:
        recommendations.append(
            "[!] Disk usage is high. "
            "Consider freeing some storage."
        )
    else:
        recommendations.append(
            "[✓] Disk space is sufficient."
        )

    # Battery
    if battery["available"]:
        battery_level = battery["percentage"]

        if battery_level < 20:
            recommendations.append(
                "[!] Battery level is critical. "
                "Connect the charger."
            )
        elif battery_level < 40:
            recommendations.append(
                "[!] Battery level is low."
            )
        else:
            recommendations.append(
                "[✓] Battery level is healthy."
            )
    else:
        recommendations.append(
            "[✓] Battery information is not available "
            "(desktop or unsupported system)."
        )

    # Network
    if network["internet"]:
        recommendations.append(
            "[✓] Internet connection is active."
        )
    else:
        recommendations.append(
            "[!] Internet connection is unavailable."
        )

    return recommendations


def display_health_report(
    score,
    status,
    recommendations
):
    """Display health score and recommendations."""

    print("\n" + "=" * 60)
    print("                 PC HEALTH ANALYSIS")
    print("=" * 60)

    print(f"{'Health Score':<22}: {score}/100")
    print(f"{'Overall Status':<22}: {status}")

    print("\n" + "-" * 60)
    print("                    RECOMMENDATIONS")
    print("-" * 60)

    for recommendation in recommendations:
        print(recommendation)

    print("=" * 60)


if __name__ == "__main__":
    print("Health module loaded successfully.")