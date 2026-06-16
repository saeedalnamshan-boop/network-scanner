Network Scanner v3

A simple Python-based network scanner that checks if a target host is reachable and scans common ports.

Features
Checks if the target host is online using ICMP ping.
Scans multiple common ports:
22 (SSH)
80 (HTTP)
443 (HTTPS)
3306 (MySQL)
Displays open and closed ports.
Uses Python sockets for port scanning.
Requirements
Python 3
Linux (tested on Kali Linux)
Usage

Run the script:

python3 scanner.py

Enter the target IP address when prompted.

Example:

Enter IP Address: 192.168.213.132

Output:

[+] Host is UP
[+] Port 22 OPEN
[+] Port 80 OPEN
[-] Port 443 CLOSED
[-] Port 3306 CLOSED

Technologies Used
Python
Socket Programming
Networking Fundamentals
Author
