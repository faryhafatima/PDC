# Parallel and Distributed Computing (PDC)

Course Assignment work for Parallel and Distributed Computing, organized chapter wise.

| Folder | Contents |
|---|---|
| [Chapter01](./Chapter01) | Function-based Python calculator with execution time measurement |
| [Chapter02](./Chapter02) | Threading examples: thread basics, lock, rlock, semaphore, condition, event, barrier, queue |
| [Chapter3](./Chapter3) | Process-based parallelism: spawning, naming, daemon, terminate, subclass, Queue, Pipe, Lock, Semaphore, Event, Barrier, Manager, Pool |
| [Chapter4](./Chapter4) | Message Passing with mpi4py: broadcast, scatter, gather, Alltoall, reduce, deadlock, virtual topology |
| [Chapter6](https://github.com/faryhafatima/PDC/blob/main/Chapter6) | Distributed Python: socket time and file transfer, Celery task queue, Pyro4 remote objects, Pyro4 chain of servers |
| [chapter7-cloud-computing](chapter7-cloud-computing) | Cloud computing: PythonAnywhere Flask app, Dockerized Flask app, AWS Lambda serverless function, with tests |

## How to run

```
chapter 1:
python Chapter01/calculator.py
chapter 2:
python Chapter02/01_defining_thread.py
chapter 3:
python Chapter3/01_spawning_process.py
```
chapter 4:
For Chapter 4 (MPI), use mpiexec instead of python:
```
mpiexec -n 5 python Chapter4/recipe_4_1_mpi_hello.py
```
See [Chapter4/README.md](./Chapter4/README.md) for all MPI run instructions.
chapter 6:
python Chapter6/01_socket_time_server.py
## Chapter 7: 
This folder has a small Flask web app, a Docker version of it, and an AWS Lambda function.
**Step 1: Open the folder**
Open a terminal in the `chapter7-cloud-computing` folder.
**Step 2: Turn on the virtual environment**
```bash
venv\Scripts\activate
```
(On Mac or Linux, use `source venv/bin/activate`.)
**Step 3: Install the requirements**
```bash
pip install -r requirements.txt
```
**Step 4: Run the tests**
```bash
pytest test_dockerize.py test_lambda_function.py -v
```
If it says `3 passed`, the code works.
**Step 5: Run the web app**
```bash
python dockerize.py
```
Open http://localhost:5000 in your browser. You will see `Hello World!`. Press `Ctrl+C` in the terminal to stop it.
**Optional: Run with Docker**
Install Docker Desktop first, then run:
```bash
docker build -t my-python-app .
docker run -p 5000:5000 my-python-app
```
Open http://localhost:5000 again.
chapter 8:
