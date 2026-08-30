import csv
import json
from datetime import datetime
from pathlib import Path


REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"


def create_report_name(extension):
    """Create timestamp-based report filename."""

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    return REPORT_DIR / f"health_{timestamp}.{extension}"


def save_json(data):
    """Save complete health report as JSON."""

    path = create_report_name("json")

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
            default=str
        )

    return str(path)


def save_csv(data):
    """Save summary information as CSV."""

    path = create_report_name("csv")

    rows = []

    performance = data.get("performance", {})

    rows.append({
        "Category": "Performance",
        "Metric": "CPU Usage",
        "Value": performance.get("cpu_usage", "")
    })

    rows.append({
        "Category": "Performance",
        "Metric": "RAM Usage",
        "Value": performance.get("ram_usage", "")
    })

    rows.append({
        "Category": "Performance",
        "Metric": "Disk Usage",
        "Value": performance.get("disk_usage", "")
    })

    rows.append({
        "Category": "Health",
        "Metric": "Health Score",
        "Value": data.get("health_score", "")
    })

    rows.append({
        "Category": "Health",
        "Metric": "Status",
        "Value": data.get("health_status", "")
    })

    with open(
        path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Category",
                "Metric",
                "Value"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    return str(path)