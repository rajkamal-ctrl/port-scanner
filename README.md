Python Port Scanner:

A lightweight, TCP Port Scanner built using Python. This tool scans a target host for open ports, identifies available services, and displays the scanning results directly in the terminal.

Features:

- TCP port scanning
- Multithreaded scanning using 
- Customizable port range
- Open port detection
- Basic service identification
- Command-line argument support
- Scanning progress indicator
- Banner grabbing (if supported by the target service)

Technologies Used:

- Python 3
- Socket Programming
- Argparse

Project Structure:

port-scanner/
│
├── scanner.py
├── README.md
└── screenshots/
    ├── scan_result.png
    └── help_menu.png

Installation:

Clone the repository:

git clone https://github.com/rajkamal-ctrl/port-scanner.git

Navigate to the project directory:

cd port-scanner

No external Python packages are required if the project uses only Python standard-library modules.

Usage

Run the scanner:

python scanner.py <target>

Example:

python scanner.py 127.0.0.1

Check available command-line options:

python scanner.py --help

Note: Adjust the commands above if your script uses different argument names or options.

Screenshots

Port Scanning Results

"Port Scanner Results" (screenshots/scan_result.png)

Command-Line Help

"Help Menu" (screenshots/help_menu.png)

How It Works

1. Accepts a target IP address or hostname.
2. Identifies the ports to scan.
3. Uses Python socket programming to establish TCP connections.
4. Identifies open ports and attempts basic service detection.
5. Displays the results in the terminal.

Learning Outcomes

Through this project, I gained practical experience with:

- Python socket programming
- TCP networking fundamentals
- Command-line argument parsing
- Basic network reconnaissance concepts

Disclaimer:

This tool is developed for educational purposes and authorized security testing only. Scan only systems that you own or have explicit permission to test.

Author

Rajkamal

GitHub: "@rajkamal-ctrl" (https://github.com/rajkamal-ctrl)
