import socket
import subprocess
import time


def get_local_ip():
    """Get the local IPv4 address."""

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]

    except Exception:
        return "Unknown"

    finally:
        sock.close()


def get_hostname():
    """Get the computer hostname."""

    try:
        return socket.gethostname()
    except Exception:
        return "Unknown"


def get_default_gateway():
    """Get the default network gateway."""

    try:
        result = subprocess.run(
            ["powershell", "-Command",
             "(Get-NetRoute -DestinationPrefix '0.0.0.0/0' | "
             "Sort-Object RouteMetric | Select-Object -First 1).NextHop"],
            capture_output=True,
            text=True,
            timeout=5
        )

        gateway = result.stdout.strip()

        return gateway if gateway else "Unknown"

    except Exception:
        return "Unknown"


def get_dns_servers():
    """Get configured DNS servers."""

    try:
        result = subprocess.run(
            ["powershell", "-Command",
             "Get-DnsClientServerAddress -AddressFamily IPv4 | "
             "Where-Object {$_.ServerAddresses} | "
             "Select-Object -ExpandProperty ServerAddresses"],
            capture_output=True,
            text=True,
            timeout=5
        )

        dns_servers = []

        for line in result.stdout.splitlines():
            line = line.strip()

            if line and line not in dns_servers:
                dns_servers.append(line)

        return dns_servers if dns_servers else ["Unknown"]

    except Exception:
        return ["Unknown"]


def check_internet():
    """Check internet connectivity."""

    try:
        start = time.perf_counter()

        sock = socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        )

        sock.close()

        latency = (time.perf_counter() - start) * 1000

        return True, latency

    except Exception:
        return False, None


def get_network_info():
    """Collect network information."""

    connected, latency = check_internet()

    return {
        "hostname": get_hostname(),
        "local_ip": get_local_ip(),
        "gateway": get_default_gateway(),
        "dns": get_dns_servers(),
        "internet": connected,
        "latency": latency,
    }


def display_network_info(info):
    """Display network information."""

    print("\n" + "=" * 60)
    print("                    NETWORK STATUS")
    print("=" * 60)

    print(f"{'Computer Name':<22}: {info['hostname']}")
    print(f"{'Local IP':<22}: {info['local_ip']}")
    print(f"{'Default Gateway':<22}: {info['gateway']}")

    dns = ", ".join(info["dns"])
    print(f"{'DNS Servers':<22}: {dns}")

    if info["internet"]:
        print(
            f"{'Internet':<22}: Connected"
        )

        if info["latency"] is not None:
            print(
                f"{'Latency':<22}: "
                f"{info['latency']:.1f} ms"
            )
    else:
        print(f"{'Internet':<22}: Disconnected")

    print("=" * 60)


if __name__ == "__main__":
    network_info = get_network_info()
    display_network_info(network_info)