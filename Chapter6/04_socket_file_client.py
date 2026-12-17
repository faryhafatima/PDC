"""Socket file transfer: the client receives the file and saves it as received.txt.
Real-world use: a student downloads a results file from the school server.
Run this SECOND, while 03_socket_file_server.py is running:
    python Chapter6/04_socket_file_client.py
"""
import socket

client = socket.socket()
host = socket.gethostname()
port = 60000

client.connect((host, port))
client.send(b"HelloServer!")

with open("received.txt", "wb") as f:
    while True:
        data = client.recv(1024)
        if not data:
            break
        f.write(data)

client.close()
print("File saved as received.txt")
