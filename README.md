# Simple Port Scanner (Now with Rich UI!)

Simple Port Scanner is a robust Python utility designed for efficient network discovery and security auditing. Leveraging the power of the `rich` library, it upgrades standard port scanning tasks with a professional, high-fidelity command-line interface (CLI). The tool allows users to seamlessly define target IP addresses and custom port ranges, automatically handling hostname resolution.

Unlike basic scanners, this application features dynamic progress bars, interactive status spinners, and vibrant color-coded logs to keep users informed in real-time. Upon completion, scan results are organized into beautiful, easy-to-read tables. This project serves as an excellent example of combining low-level network programming with modern UI principles for a superior user experience.

## Features

- **Stylish Banner**: A nice welcome screen.
- **Color-Coded Output**: Easy to read success/error messages.
- **Progress Bar**: Visual feedback during the scan.
- **Formatted Tables**: Clear presentation of scan results.

## Skills Demonstrated

- **Python Scripting**: Writing modular and structured Python code.
- **Socket Programming**: Implementing low-level network communication and TCP connections.
- **CLI Development**: Creating interactive command-line interfaces with user input validation.
- **UI/UX Design**: Utilizing the `rich` library to build modern, aesthetic terminal applications.
- **Error Handling**: robust management of exceptions, timeouts, and user interrupts.

## Prerequisites

You need to install the `rich` library before running the script:

```bash
pip install rich
```

## How to Run

1. Make sure you have Python installed.
2. Open a terminal or command prompt.
3. Navigate to the directory where this script is saved.

   ```bash
   cd "C:\Users\Vraj\OneDrive\Desktop\New folder\Simple Port Scanner"
   ```

4. Run the script:

   ```bash
   python port_scanner.py
   ```

## Instructions

1. Enter the target IP address or hostname (e.g., `google.com` or `127.0.0.1`).
2. Enter the starting port range (default is 1).
3. Enter the ending port range (default is 1024).

The script will scan the specified range of ports and list which ones are OPEN.

## Notes

- Scanning ports on systems you do not own or have permission to scan may be illegal or against usage policies. Only scan your own network or systems you have explicit authorization to test.
- This script uses `socket.connect_ex()` which returns `0` if the connection is successful (port is open).
