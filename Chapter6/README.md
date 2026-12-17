# Chapter 06: Distributed Python

| File | Concept | Real-world use |
|---|---|---|
| 01_socket_time_server.py | Socket server sends the time | Clock server for a school network |
| 02_socket_time_client.py | Socket client asks for the time | Lab computer checks the school clock |
| 03_socket_file_server.py | Socket file transfer (server) | School server sends a results file |
| 04_socket_file_client.py | Socket file transfer (client) | Student downloads a results file |
| add_task.py | Celery task (helper file) | Background jobs such as emails or invoices |
| 05_celery_add_main.py | Celery: send a task to a worker | Website sends a job and keeps going |
| 06_pyro_server.py | Pyro4 remote object (server) | Service other programs call like a function |
| 07_pyro_client.py | Pyro4 remote call (client) | Kiosk asks a central server for data |
| chain_topology.py | Chain of Pyro4 objects (helper file) | Order pipeline: checkout, payment, warehouse |
| 08_chain_server_1.py | Chain step 1 | First step of the pipeline |
| 09_chain_server_2.py | Chain step 2 | Second step of the pipeline |
| 10_chain_server_3.py | Chain step 3 | Third step of the pipeline |
| 11_chain_client.py | Starts the chain and prints the result | Checkout page waits for the final status |

Files named `add_task.py` and `chain_topology.py` have no number because other scripts import them.

## Setup
- Socket examples: no install needed.
- Celery: `pip install celery`, then install and start RabbitMQ (it needs Erlang).
- Pyro4: `pip install Pyro4`.

On Windows, set this once for Celery in PowerShell before starting the worker:
```
$env:FORKED_BY_MULTIPROCESSING = "1"
```

## How to run

### 1. Socket time server
Terminal 1 (start first):
```
python Chapter6/01_socket_time_server.py
```
Terminal 2:
```
python Chapter6/02_socket_time_client.py
```

### 2. Socket file transfer
Terminal 1 (start first):
```
python Chapter6/03_socket_file_server.py
```
Terminal 2:
```
python Chapter6/04_socket_file_client.py
```
This creates `received.txt` in the folder you run from.

### 3. Celery add task
Start RabbitMQ. Then, from inside the Chapter6 folder:
```
cd Chapter6
celery -A add_task worker --loglevel=info
```
In a second terminal, from the same folder:
```
python 05_celery_add_main.py
```
Check the worker window for the result, `10`.

### 4. Pyro4 greeting
Terminal 1 (name server, leave it running):
```
python -m Pyro4.naming
```
Terminal 2:
```
python Chapter6/06_pyro_server.py
```
Terminal 3:
```
python Chapter6/07_pyro_client.py
```
Type a name when asked. The client prints `Hi welcome <name>`.

### 5. Pyro4 chain
Terminal 1: `python -m Pyro4.naming`
Terminal 2: `python Chapter6/08_chain_server_1.py`
Terminal 3: `python Chapter6/09_chain_server_2.py`
Terminal 4: `python Chapter6/10_chain_server_3.py`
Terminal 5, after all three servers show "started":
```
python Chapter6/11_chain_client.py
```
Expected result: `['passed on from 1', 'passed on from 2', 'passed on from 3', 'complete at 1']`

Start the servers in order (name server, then the servers, then the client) and keep each one running until the client finishes.
