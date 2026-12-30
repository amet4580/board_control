import socket
import threading
import time
import sys

HOST = "192.168.2.162"   # change to the receiver's IP address
PORT = 5050          # must match the receiver's port
RECONNECT_DELAY = 3  # seconds to wait before retrying a connection

class Sender:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.sock = None
        self.connected = False
        self.stop_requested = False
        self.reconnecting = False

    def connect_loop(self):
        """Keep trying to connect until it succeeds (or stop is requested)."""
        self.reconnecting = True
        while not self.stop_requested and not self.connected:
            try:
                print(f"[*] Trying to connect to {self.host}:{self.port} ...")
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(5)
                s.connect((self.host, self.port))
                s.settimeout(None)
                self.sock = s
                self.connected = True
                print("[+] Connected! You can start typing messages.")
            except OSError as e:
                print(f"[!] Connection failed ({e}). Retrying in {RECONNECT_DELAY}s...")
                time.sleep(RECONNECT_DELAY)
        self.reconnecting = False

    def send_loop(self):
        """Main thread: read typed input and send it."""
        while not self.stop_requested:
            try:
                msg = input("> ")
            except (EOFError, KeyboardInterrupt):
                print("\n[*] Exiting sender.")
                self.stop_requested = True
                break

            if msg.strip().lower() in ("quit", "exit"):
                self.stop_requested = True
                break

            if not self.connected:
                print("[!] Not connected yet, message not sent.")
                continue

            try:
                assert self.sock is not None
                self.sock.sendall(msg.encode())
            except OSError as e:
                print(f"[!] Failed to send ({e}).")
                self._handle_disconnect()

        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass

    def _handle_disconnect(self):
        """On any send error, drop the socket and start reconnecting."""
        self.connected = False
        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None
        if not self.reconnecting:
            threading.Thread(target=self.connect_loop, daemon=True).start()

    def run(self):
        # Initial connection attempt runs in the background so input()
        # is available right away; messages just queue as "not connected"
        # (and get dropped with a warning) until the connection is live.
        threading.Thread(target=self.connect_loop, daemon=True).start()
        self.send_loop()


if __name__ == "__main__":
    print("=== Sender (send-only) ===")
    print(f"Target: {HOST}:{PORT}")
    print("Type 'quit' or 'exit' to stop.\n")
    sender = Sender(HOST, PORT)
    sender.run()
    sys.exit(0)