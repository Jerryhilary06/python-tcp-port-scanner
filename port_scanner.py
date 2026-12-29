import sys
import argparse
import socket
import time


def valid_port(port):
    try:
        # Convert the command-line input from a string to an integer
        port = int(port)

    except ValueError:
        raise argparse.ArgumentTypeError(
            "Port must be an integer"

        )

    # Check that the port is within the valid TCP port range
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError(
            "Port must be between 1 and 65535"
        )

    return port

def valid_ports(value):
    # Check whether the input contains a port range
    if "-" in value:
        parts = value.split("-")

        if len(parts) != 2:
            raise argparse.ArgumentTypeError(
                "Use the format START-END"
            )

        start = valid_port(parts[0])
        end = valid_port(parts[1])

        if start > end:
            raise argparse.ArgumentTypeError(
                "Starting port cannot exceed ending port"
            )
        # returns a list of ports in the specified range
        return list(range(start, end + 1))

    # Otherwise, validate a single port
    return [valid_port(value)]

def scan_port(target, port, timeout):
    """Attempt a TCP connection to one target port."""

    my_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    my_socket.settimeout(timeout)
    start_time = time.perf_counter()

    status = "UNKNOWN"

    try:
        my_socket.connect((target, port))
        status = "OPEN"

    except ConnectionRefusedError:
        status = "CLOSED"

    except socket.timeout:
        status = "NO RESPONSE (TIMEOUT)"

    except OSError as error:
        status = f"ERROR: {error}"

    finally:
        elapsed = time.perf_counter() - start_time
        my_socket.close()

    return status, elapsed

def main():
    # Create an argument parser for command-line arguments
    parser = argparse.ArgumentParser(
        description="A simple TCP port scanner"
    )

    # Register the command-line arguments(--ports and --target)
    parser.add_argument(
        "--ports",
        type=valid_ports,
        default=[8000],
        help="Port to scan or port range (e.g. 8000 or 8000-8010)"
    )

    parser.add_argument(
        "--target",
        required=True,
        help="IP address or hostname to scan"
    ) 

    # Parse the command-line arguments
    args = parser.parse_args()


    target = args.target
    ports = args.ports

    # DNS resolution of the target hostname to an IP address 
    try:
        resolved_ip = socket.gethostbyname(target)

    except socket.gaierror:
        print(f"Unable to resolve target: {target}")
        sys.exit(1)
    
    # Set a timeout for socket operations (in seconds)
    timeout = 3

    # Collect results from every scanned port
    results = []

    for port in ports:
        status, elapsed = scan_port(resolved_ip, port, timeout)
        results.append((port, status, elapsed))


    # Display collected results
    for port, status, elapsed in results:
        print(f"Port {port}: {status} ({elapsed:.3f} seconds)")

    open_ports = 0
    closed_ports = 0
    timeout_ports = 0
    error_ports = 0
    total_time = 0

 
    for port, status, elapsed in results:

        if status == "OPEN":
            open_ports += 1

        elif status == "CLOSED":
            closed_ports += 1

        elif status == "NO RESPONSE (TIMEOUT)":
            timeout_ports += 1

        elif status.startswith("ERROR"):
            error_ports += 1

    for port, status, elapsed in results:
        total_time += elapsed

    print("\n--- SCAN SUMMARY ---")
    print(f"Open ports: {open_ports}")
    print(f"Closed ports: {closed_ports}")
    print(f"Timed out: {timeout_ports}")
    print(f"Errors: {error_ports}")
    print(f"Total scanned: {len(results)}")
    print(f"Total scan time: {total_time:.3f} seconds")
    print(f"Target: {target}")
    print(f"Resolved IP: {resolved_ip}")



if __name__ == "__main__":
    main()