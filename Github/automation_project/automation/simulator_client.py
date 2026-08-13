"""Simple client for the virtual phone simulator."""

import socket

HOST = "127.0.0.1"
PORT = 9999


def run_client() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        response = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        print(f"Simulator says: {response}")

        for message in ["PAIR", "CONNECT", "STATUS", "APP: CHECK_BLUETOOTH", "DISCONNECT"]:
            print(f"Sending: {message}")
            sock.sendall(f"{message}\n".encode("utf-8"))
            response = sock.recv(1024).decode("utf-8", errors="ignore").strip()
            print(f"Response: {response}")


if __name__ == "__main__":
    run_client()
