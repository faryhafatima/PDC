"""Using the socket module: a time server that sends the current time to each client.
Real-world use: a clock server that gives exact time to devices on a school network.
Run this FIRST in one terminal: python Chapter6/01_socket_time_server.py
"""
import socket
import time

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 9999

server.bind((host, port))
server.listen(5)
print(f"Time server listening on {host}:{port}")

while True:
    conn, addr = server.accept()
    print("Connected with", addr)
    now = time.ctime(time.time()) + "\r\n"
    conn.send(now.encode("ascii"))
    conn.close()
