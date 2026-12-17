"""Pyro4 remote method call: the client calls welcomeMessage() on the server.
Real-world use: a kiosk program asking a central server for a greeting or record.
Run this AFTER the name server and 06_pyro_server.py are running:
    python Chapter6/07_pyro_client.py
"""
import Pyro4

name = input("What is your name? ").strip()
server = Pyro4.Proxy("PYRONAME:server")
print(server.welcomeMessage(name))
