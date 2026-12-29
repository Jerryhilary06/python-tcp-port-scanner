import argparse
import pytest
import socket
from unittest.mock import patch

from port_scanner import valid_port, valid_ports, scan_port


# Test valid port numbers
@pytest.mark.parametrize("value, expected", [
    ("1", 1),
    ("8000", 8000),
    ("65535", 65535)
])
def test_valid_port_accepts_valid_values(value, expected):
    assert valid_port(value) == expected


# Test invalid port numbers
@pytest.mark.parametrize("value", [
    "0",
    "65536",
    "abc"
])
def test_valid_port_rejects_invalid_values(value):
    with pytest.raises(argparse.ArgumentTypeError):
        valid_port(value)


# Test valid single ports and port ranges
@pytest.mark.parametrize("value, expected", [
    ("8000", [8000]),
    ("8000-8003", [8000, 8001, 8002, 8003]),
    ("1-3", [1, 2, 3])
])
def test_valid_ports_accepts_valid_values(value, expected):
    assert valid_ports(value) == expected

# Test invalid port ranges
@pytest.mark.parametrize("value", [
    "8005-8000",
    "8000-70000",
    "abc-def",
    "8000-"
])
def test_valid_ports_rejects_invalid_values(value):
    with pytest.raises(argparse.ArgumentTypeError):
        valid_ports(value)


# Test scan_port when connection is successful
@patch("port_scanner.socket.socket")
def test_scan_port_returns_open(mock_socket):
    mock_connection = mock_socket.return_value
    mock_connection.connect_ex.return_value = 0

    status, elapsed = scan_port("127.0.0.1", 8000, 3)

    assert status == "OPEN"
    assert elapsed >= 0
    mock_connection.close.assert_called_once()


# Test scan_port when connection is refused
@patch("port_scanner.socket.socket")
def test_scan_port_returns_closed(mock_socket):
    mock_connection = mock_socket.return_value
    mock_connection.connect.side_effect = ConnectionRefusedError

    status, elapsed = scan_port("127.0.0.1", 8000, 3)

    assert status == "CLOSED"
    assert elapsed >= 0
    mock_connection.close.assert_called_once()


# Test scan_port when connection times out
@patch("port_scanner.socket.socket")
def test_scan_port_returns_timeout(mock_socket):
    mock_connection = mock_socket.return_value
    mock_connection.connect.side_effect = socket.timeout

    status, elapsed = scan_port("127.0.0.1", 8000, 3)

    assert status == "NO RESPONSE (TIMEOUT)"
    assert elapsed >= 0
    mock_connection.close.assert_called_once()


def test_scan_port_detects_open_local_port():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.bind(("127.0.0.1", 0))
    server.listen(1)

    port = server.getsockname()[1]

    try:
        status, elapsed = scan_port(
            "127.0.0.1",
            port,
            1
        )
    finally:
        server.close()

    assert status == "OPEN"
    assert elapsed >= 0