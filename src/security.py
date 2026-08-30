import json
import subprocess


def run_powershell(command):
    """Run PowerShell command and return output."""

    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-Command",
                command
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        return result.stdout.strip()

    except Exception:
        return ""


def get_firewall_status():
    """Get Windows Firewall status."""

    command = (
        "Get-NetFirewallProfile | "
        "Select-Object Name, Enabled | "
        "ConvertTo-Json"
    )

    output = run_powershell(command)

    firewall = {
        "Domain": False,
        "Private": False,
        "Public": False
    }

    if not output:
        return firewall

    try:
        data = json.loads(output)

        if isinstance(data, dict):
            data = [data]

        for item in data:
            name = item.get("Name")
            enabled = item.get("Enabled")

            if name in firewall:
                firewall[name] = bool(enabled)

    except Exception:
        pass

    return firewall


def get_antivirus_status():
    """Detect antivirus products registered with Windows Security Center."""

    command = """
    Get-CimInstance -Namespace root/SecurityCenter2 `
    -ClassName AntiVirusProduct |
    Select-Object displayName, productState |
    ConvertTo-Json -Compress
    """

    output = run_powershell(command)

    providers = []

    if not output:
        return {
            "providers": [],
            "active": False
        }

    try:
        data = json.loads(output)

        if isinstance(data, dict):
            data = [data]

        for item in data:
            name = item.get("displayName", "Unknown")
            state = item.get("productState")

            providers.append({
                "name": name,
                "state": state
            })

    except Exception:
        return {
            "providers": [],
            "active": False
        }

    # Detect known active antivirus processes.
    # This provides a practical fallback for third-party antivirus
    # such as Bitdefender.

    active_processes = run_powershell(
        "Get-Process | Select-Object -ExpandProperty ProcessName"
    ).lower()

    active = False

    for provider in providers:
        name = provider["name"].lower()

        if "bitdefender" in name:
            if (
                "bdagent" in active_processes
                or "vsserv" in active_processes
                or "bdservicehost" in active_processes
            ):
                active = True

        elif "defender" in name:
            if (
                "msmpeng" in active_processes
                or "securityhealthservice" in active_processes
            ):
                active = True

    return {
        "providers": providers,
        "active": active
    }


def get_security_info():
    """Collect complete security information."""

    firewall = get_firewall_status()
    antivirus = get_antivirus_status()

    firewall_active = all(firewall.values())

    if antivirus["providers"]:
        antivirus_names = [
            provider["name"]
            for provider in antivirus["providers"]
        ]
    else:
        antivirus_names = []

    if antivirus["active"] and firewall_active:
        overall = "PROTECTED"

    elif antivirus["active"]:
        overall = "PARTIALLY PROTECTED"

    elif firewall_active:
        overall = "FIREWALL ONLY"

    else:
        overall = "AT RISK"

    return {
        "firewall": firewall,
        "firewall_active": firewall_active,
        "antivirus": antivirus_names,
        "antivirus_active": antivirus["active"],
        "overall": overall
    }


def display_security_info(info):
    """Display security information."""

    print("\n" + "=" * 60)
    print("                    SECURITY")
    print("=" * 60)

    print("Windows Firewall:")

    for profile in ["Domain", "Private", "Public"]:
        status = (
            "ON"
            if info["firewall"].get(profile, False)
            else "OFF"
        )

        print(
            f"  {profile:<12}: {status}"
        )

    print("\nAntivirus:")

    if info["antivirus"]:
        for name in info["antivirus"]:
            print(
                f"  Provider    : {name}"
            )

        print(
            f"  Status      : "
            f"{'ACTIVE' if info['antivirus_active'] else 'INACTIVE'}"
        )

    else:
        print("  Provider    : None detected")
        print("  Status      : INACTIVE")

    print("\nSecurity Status:")
    print(
        f"  Overall     : {info['overall']}"
    )

    print("=" * 60)


if __name__ == "__main__":
    security_info = get_security_info()
    display_security_info(security_info)