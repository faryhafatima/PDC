"""Chain topology client: starts the chain at server 1 and prints the full result.
Real-world use: a checkout page that starts an order pipeline and waits for the final status.
Run this LAST, after all three chain servers are running:
    python Chapter6/11_chain_client.py
"""
import Pyro4

obj = Pyro4.Proxy("PYRONAME:example.chainTopology.1")
print("Result =", obj.process(["hello"]))
