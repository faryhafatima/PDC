# Parallel and Distributed Computing (PDC)

Course Assignment work for Parallel and Distributed Computing, organized chapter wise.

| Folder | Contents |
|---|---|
| [Chapter01](./Chapter01) | Function-based Python calculator with execution time measurement |
| [Chapter02](./Chapter02) | Threading examples: thread basics, lock, rlock, semaphore, condition, event, barrier, queue |
| [Chapter3](./Chapter3) | Process-based parallelism: spawning, naming, daemon, terminate, subclass, Queue, Pipe, Lock, Semaphore, Event, Barrier, Manager, Pool |
| [Chapter4](./Chapter4) | Message Passing with mpi4py: broadcast, scatter, gather, Alltoall, reduce, deadlock, virtual topology |
| [Chapter6](https://github.com/faryhafatima/PDC/blob/main/Chapter6) | Distributed Python: socket time and file transfer, Celery task queue, Pyro4 remote objects, Pyro4 chain of servers |

## How to run

```
python Chapter01/calculator.py
python Chapter02/01_defining_thread.py
python Chapter3/01_spawning_process.py
```
For Chapter 4 (MPI), use mpiexec instead of python:
```
mpiexec -n 5 python Chapter4/recipe_4_1_mpi_hello.py
```
See [Chapter4/README.md](./Chapter4/README.md) for all MPI run instructions.
python Chapter6/01_socket_time_server.py
