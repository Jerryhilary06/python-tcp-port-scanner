import argparse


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


parser = argparse.ArgumentParser()

parser.add_argument(
    "--port",
    type=valid_port,
    default=8000,
    help="Port number to scan"
)

parser.add_argument(
    "--target",
    required=True,
    help="IP address or hostname to scan"
)

def main():
    args = parser.parse_args()

    print(f"Selected port: {args.port}")

if __name__ == "__main__":
    main()
