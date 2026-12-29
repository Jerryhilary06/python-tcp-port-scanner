import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 8080))

server.listen()

print("Server is listening on port 8080...")

connection, address = server.accept()

print(f"Connection received from {address}")

connection.close()
server.close()
