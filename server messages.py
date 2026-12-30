import socket
import subprocess

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0",49152))
server.listen(1)

conn, addr = server.accept()

while True:

    message = conn.recv(1024).decode()

    if not message:

        break

    subprocess.run(["powershell.exe", "-NoProfile", "-Command",message])
