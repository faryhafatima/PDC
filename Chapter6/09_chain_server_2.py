"""Chain topology server 2: receives a message and forwards it to server 3.
Real-world use: one step of an order pipeline.
Run order: name server first, then servers 1, 2 and 3 in three separate terminals:
    python Chapter6/09_chain_server_2.py
"""
import Pyro4
from chain_topology import Chain

CURRENT = "2"
NEXT = "3"


def main():
    servername = "example.chainTopology." + CURRENT
    daemon = Pyro4.Daemon()
    obj = Chain(CURRENT, NEXT)
    uri = daemon.register(obj)
    ns = Pyro4.locateNS()
    ns.register(servername, uri)
    print("server_%s started" % CURRENT)
    daemon.requestLoop()


if __name__ == "__main__":
    main()
