import socket
import threading
import subprocess
# command=input()
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(())
# subprocess.run(["powershell.exe", "-NoProfile", "-Command",command])
