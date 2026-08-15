import ipaddress
import platform
import socket
import subprocess

PORTS = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
}


def validate_target(target):
    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        return False


def ping_host(target):
    flag = "-n" if platform.system().lower() == "windows" else "-c"

    result = subprocess.run(
        ["ping", flag, "1", target],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    return result.returncode == 0


def scan_port(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)

            result = sock.connect_ex((target, port))

            return result == 0

    except socket.error:
        return False


def main():
    print("Network Scanner v4")
    print("==================")

    target = input("Enter IP Address: ").strip()

    if not validate_target(target):
        print("[-] Invalid IP address")
        return

    print(f"\nScanning: {target}")

    if ping_host(target):
        print("[+] Host responded to ping")
    else:
        print("[!] No ping response - continuing port scan")

    print("\nPort Scan Results")
    print("-----------------")

    for port, service in PORTS.items():
        if scan_port(target, port):
            print(f"[+] Port {port:<5} {service:<6} OPEN")
        else:
            print(f"[-] Port {port:<5} {service:<6} NO CONNECTION")


if __name__ == "__main__":
    main()
    
