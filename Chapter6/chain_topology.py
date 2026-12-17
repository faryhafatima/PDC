"""Chain topology (helper file, imported by the chain server scripts).
Real-world use: an order pipeline, where checkout passes the order to payment, then to the warehouse,
and the last step reports back to checkout.
Each Chain object forwards the message to the next server and collects the answers.
"""
import Pyro4


@Pyro4.expose
class Chain(object):
    def __init__(self, name, next_server):
        self.name = name
        self.next_serverName = next_server
        self.next_server = None

    def process(self, message):
        if self.next_server is None:
            self.next_server = Pyro4.Proxy("PYRONAME:example.chainTopology." + self.next_serverName)

        if self.name in message:
            print("Back at %s; the chain is closed!" % self.name)
            return ["complete at " + self.name]

        print("%s forwarding the message to the object %s" % (self.name, self.next_serverName))
        message.append(self.name)
        result = self.next_server.process(message)
        result.insert(0, "passed on from " + self.name)
        return result
