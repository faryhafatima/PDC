"""Using the socket module: a client that asks the time server for the time.
Real-world use: a lab computer that checks the school clock before logging attendance.
Run this SECOND, in another terminal, while 01_socket_time_server.py is running:
    python Chapter6/02_socket_time_client.py
"""
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 9999

client.connect((host, port))
tm = client.recv(1024)
client.close()

print("Time from server:", tm.decode("ascii"))
