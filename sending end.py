import socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


ip = str(input("Enter ip adress"))
print(ip) 
client.connect((ip,49152))

while True:
    message = input("Type command: ")

    if message == "exit":
        client.close()
        break

    client.send(message.encode())