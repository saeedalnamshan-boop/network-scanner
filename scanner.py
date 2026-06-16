import os
import socket

print("Network Scanner v3")
print("===================")

target = input("Enter IP Address: ")

print("\nScanning:", target)

result = os.system("ping -c 1 " + target)

if result == 0:
    print("[+] Host is UP")

ports = [22, 80, 443, 3306]

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    if sock.connect_ex((target, port)) == 0:
        print(f"[+] Port {port} OPEN")
    else:
        print(f"[-] Port {port} CLOSED")

    sock.close()


