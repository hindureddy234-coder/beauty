"""Simulate a virtual phone for app connection testing.

This script uses a local socket to mock a Bluetooth-style connection.
Run the simulator first, then connect using the simulator client.
"""

import socket
from typing import Tuple

HOST = "127.0.0.1"
PORT = 9999


def handle_client(connection: socket.socket, address: Tuple[str, int]) -> None:
    print(f"Client connected from {address}")
    connection.sendall(b"VIRTUAL_PHONE_READY\n")

    try:
        while True:
            data = connection.recv(1024)
            if not data:
                break

            request = data.decode("utf-8", errors="ignore").strip()
            print(f"Received: {request}")

            if request.upper() == "PAIR":
                connection.sendall(b"PAIR_OK\n")
            elif request.upper() == "CONNECT":
                connection.sendall(b"CONNECT_OK\n")
            elif request.upper() == "DISCONNECT":
                connection.sendall(b"DISCONNECT_OK\n")
                break
            elif request.upper() == "STATUS":
                connection.sendall(b"PHONE_STATUS:OK\n")
            elif request.upper().startswith("APP:"):
                command = request[4:].strip()
                connection.sendall(f"APP_COMMAND_RECEIVED:{command}\n".encode("utf-8"))
            else:
                connection.sendall(b"UNKNOWN_COMMAND\n")
    finally:
        connection.close()
        print(f"Client disconnected from {address}")


def start_simulator() -> None:
    print(f"Starting virtual phone simulator on {HOST}:{PORT}")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sock.bind((HOST, PORT))
        server_sock.listen(1)

        while True:
            conn, addr = server_sock.accept()
            handle_client(conn, addr)


if __name__ == "__main__":
    start_simulator()
