# Network Scanner v4

A lightweight Python network scanner built to practice host discovery, TCP port scanning, input validation, socket programming, and secure coding within a controlled cybersecurity lab environment.

## Features

- Validates IPv4 and IPv6 addresses before scanning
- Checks whether a target responds to ICMP ping
- Scans common TCP ports using Python sockets
- Identifies common services by port number
- Continues TCP scanning even when ICMP does not respond
- Uses socket timeouts to prevent indefinite connections
- Avoids passing user input directly to shell commands

## Ports Scanned

| Port | Service |
|------|---------|
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |

## Requirements

- Python 3
- Linux or Windows
- Network access to an authorized target

No external Python packages are required.

## Usage

Run the scanner:

    python3 scanner.py

Then enter the target IP address when prompted.

Example:

    Network Scanner v4
    ==================
    Enter IP Address: 192.168.20.10

    Scanning: 192.168.20.10

    Port Scan Results
    -----------------

The scanner attempts a TCP connection to each configured port and reports whether a connection can be established.

## Home Lab Testing

The Network Scanner project has been tested within an isolated cybersecurity home lab using Kali Linux and authorized lab targets.

Testing activities included:

- Host connectivity checks
- TCP port scanning
- Common service identification
- Network reconnaissance
- Testing against systems within the controlled lab environment

The lab environment uses pfSense for network control and has been developed across VMware Workstation and Oracle VirtualBox.

## Security Improvements in v4

Earlier development used a shell-based approach for host discovery.

Version 4 improves the implementation by:

- Validating the target IP address before execution
- Using `subprocess.run()` with argument lists
- Avoiding direct insertion of user input into shell commands
- Using Python socket context management
- Applying connection timeouts
- Separating functionality into reusable functions

These changes improve code structure and reduce command-injection risk.

## Technologies & Concepts

- Python
- Socket Programming
- TCP/IP
- ICMP
- Network Reconnaissance
- Port Scanning
- Input Validation
- Secure Coding
- Cybersecurity Home Lab

## Skills Demonstrated

This project demonstrates practical experience with:

- Basic Python security tooling
- TCP socket connections
- Network service discovery
- Host connectivity testing
- Input validation
- Secure coding principles
- Network troubleshooting
- Cybersecurity lab testing

## Project Scope

This project was developed and tested in an isolated cybersecurity home lab using Kali Linux and authorized lab targets.

Testing included host connectivity checks and TCP port scanning against systems within the controlled lab environment.

The project is intended strictly for cybersecurity education, personal lab experimentation, and authorized security testing.

## Project Status

**Active / Ongoing**

The scanner will continue to be improved as additional functionality is developed and tested.

Future features will only be documented as completed after they have been implemented and verified.

## Ethical Use

This tool is intended exclusively for systems owned by or explicitly authorized for testing.

Do not use this tool to scan systems without permission.

## Author

**Saeed Alnamshan**

Cybersecurity | GRC | Cyber Defense
