import socket
import concurrent.futures

# List of IPs to check
ips = [
    "192.168.1.35",
    "192.168.1.48",
    "192.168.1.41",
    "192.168.1.34",
    "192.168.1.50",
    "192.168.1.46",
    "192.168.1.40",
    "192.168.1.38",
    "192.168.1.33",
    "192.168.1.52",
    "192.168.1.47",
    "192.168.1.36",
    "192.168.1.53",
    "192.168.1.37",
    "192.168.1.39",
    "192.168.1.59",
    "192.168.1.42",
    "192.168.1.55",
    "192.168.1.43",
    "192.168.1.45",
]

PORT = 22  # SSH port
TIMEOUT = 2  # seconds


def check_ssh(ip):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)
    try:
        s.connect((ip, PORT))
        s.close()
        return ip, True
    except (socket.timeout, socket.error):
        return ip, False


if __name__ == "__main__":
    print("Scanning for SSH servers...\n")
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(check_ssh, ips)

    for ip, status in results:
        if status:
            print(f"[OPEN] SSH found on {ip}")
        else:
            print(f"[CLOSED] No SSH on {ip}")
