import socket

target = "127.0.0.1"
port = 8080

my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

result = my_socket.connect_ex((target, port))

if result == 0:
    print(f"Port {port} is OPEN")
else:
    print(f"Port {port} is CLOSED or unavailable")

my_socket.close()
