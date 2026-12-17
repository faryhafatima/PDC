"""Pyro4 remote method call: a server object that clients call like a normal function.
Real-world use: a university info service that other programs can call from another computer.
Run order:
  1. python -m Pyro4.naming          (name server, leave it running)
  2. python Chapter6/06_pyro_server.py
"""
import Pyro4


class Server(object):
    @Pyro4.expose
    def welcomeMessage(self, name):
        return "Hi welcome " + str(name)


def startServer():
    server = Server()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(server)
    ns.register("server", uri)
    print("Ready. Object uri =", uri)
    daemon.requestLoop()


if __name__ == "__main__":
    startServer()
