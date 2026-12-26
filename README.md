# Subnet Calculator

A Python-based IPv4 Subnet Calculator that calculates network information using an IP address and subnet mask or CIDR notation.

## Features

- IPv4 address validation
- Subnet mask and CIDR input support
- Network address calculation
- Broadcast address calculation
- Total IP address calculation
- Usable host count calculation
- First and last usable IP calculation
- Special subnet support: /30, /31 and /32
- Detailed error messages
- Empty input validation

## Technologies Used

- Python
- ipaddress library

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

## Example Input

```text
IP Address: 192.168.1.10
Subnet Mask or CIDR: 255.255.255.0
```

## Example Output

```text
IP Address: 192.168.1.10
Subnet Mask: 255.255.255.0
CIDR: /24
Network Address: 192.168.1.0
Broadcast Address: 192.168.1.255
Total IP Addresses: 256
Usable Hosts: 254
First Usable IP: 192.168.1.1
Last Usable IP: 192.168.1.254
```

## Project Purpose

This project was developed to practice Python programming, IPv4 addressing, subnetting, input validation and exception handling.