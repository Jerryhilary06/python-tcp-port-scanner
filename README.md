# Python TCP Port Scanner

A command-line TCP port scanner built with Python.

## Features

- Scans individual TCP ports.
- Supports port ranges.
- Identifies open and closed ports.
- Handles connection timeouts and socket errors.
- Resolves hostnames to IP addresses.
- Includes automated tests using pytest.

## Requirements

- Python 3.13+
- pytest

## Usage

Scan a single port:

</> Bash
``` python port_scanner.py --target 127.0.0.1 --ports 8000 ```

Scan a range of ports:

</> Bash
``` python port_scanner.py --target 127.0.0.1 --ports 8000-8010 ```

## Running Tests

</> Bash
``` python -m pytest -v ```

## Testing

The project includes unit tests using mocked socket connections
and a local integration test using a real TCP connection.

## Disclaimer

Only scan systems and networks you own or have explicit
permission to test.
