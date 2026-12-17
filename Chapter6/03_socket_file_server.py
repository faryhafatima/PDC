"""Socket file transfer: the server sends a file in small chunks.
Real-world use: a school server sends a results or notice file to a student's computer.
Run this FIRST: python Chapter6/03_socket_file_server.py
The file mytext.txt is created automatically if it does not exist.
"""
import os
import socket

FILENAME = "mytext.txt"
if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as f:
        f.write("This is a sample file sent over a socket.\n")

server = socket.socket()
host = socket.gethostname()
port = 60000

server.bind((host, port))
server.listen(5)
print("File server listening...")

while True:
    conn, addr = server.accept()
    print("Got connection from", addr)
    hello = conn.recv(1024).decode()
    print("Client said:", hello)

    with open(FILENAME, "rb") as f:
        while True:
            chunk = f.read(1024)
            if not chunk:
                break
            conn.sendall(chunk)

    print("Done sending", FILENAME)
    conn.close()
