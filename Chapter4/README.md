# Chapter 4: Message Passing (MPI with mpi4py)

## Setup
- Install MPI and the Python module: `pip install mpi4py` (you also need MPICH, or MS-MPI on Windows).
- Run any script with: `mpiexec -n <number of processes> python <file>.py`
- The number after `-n` is how many copies of the program run at the same time.

## The big idea in easy words
- **MPI** lets separate processes talk by sending messages. They do not share memory.
- Every process runs the **same program**. Each one checks its **rank** (its number) to decide what to do. This is called **SPMD** (Single Program, Multiple Data).
- A **communicator** (`MPI.COMM_WORLD`) is the group of all processes.
- Two kinds of talk:
  - **Point-to-point:** one process to one process (`send` and `recv`).
  - **Collective:** a whole group talks together (`bcast`, `scatter`, `gather`, `Alltoall`, `Reduce`).

## Recipe summary

| File | Recipe | What it does (easy words) | Key function |
|---|---|---|---|
| recipe_4_1 | Using mpi4py | Each process prints hello and its rank | `Get_rank()`, `Get_size()` |
| recipe_4_2 | Point-to-point | Process 0 sends a number to 4, process 1 sends text to 8 | `send(data, dest=)`, `recv(source=)` |
| recipe_4_3 | Avoiding deadlock | Two processes wait for each other forever. Fix: change the order, or use `sendrecv` | `sendrecv` |
| recipe_4_4 | Broadcast | Root sends the SAME value to everyone | `bcast(data, root=0)` |
| recipe_4_5 | Scatter | Root cuts a list up, each process gets one piece | `scatter(list, root=0)` |
| recipe_4_6 | Gather | Everyone sends one value, the root gets a list of all | `gather(data, root=0)` |
| recipe_4_7 | Alltoall | Everyone sends a piece to everyone (like a total exchange) | `Alltoall(send, recv)` |
| recipe_4_8 | Reduce | Add up all the arrays, element by element, on the root | `Reduce(send, recv, op=MPI.SUM)` |
| recipe_4_9 | Virtual topology | Arrange processes in a 2D grid (mesh) or a torus, so each one knows its neighbours | `Create_cart`, `Get_coords`, `Shift` |

## Things to remember for the paper
- **Blocking:** `send` and `recv` wait until the data is safe to use.
- **Deadlock:** happens when two processes both wait to receive first. Fix: one sends first, the other receives first, or use `sendrecv`.
- **Scatter list size:** the list must have exactly as many items as processes. Otherwise you get an error.
- **Broadcast vs scatter:** broadcast = same data to all; scatter = different pieces to each.
- **Gather vs scatter:** gather is the reverse of scatter.
- **Reduce operations:** `MPI.SUM`, `MPI.MAX`, `MPI.MIN`, `MPI.PROD`, `MPI.LAND`, `MPI.MAXLOC`, `MPI.MINLOC`.
- **Mesh vs torus:** in a mesh the edge processes have no neighbour (`-1`). In a torus the edges wrap around.

## Quiz (answers at the bottom)
1. What is a rank?
2. Why does every process run the same program but still do different things?
3. What is the difference between `bcast` and `scatter`?
4. What is `gather` the opposite of?
5. Why does `recipe_4_3` hang in `bad` mode?
6. Name two ways to fix the deadlock.
7. In `recipe_4_8`, what does `Reduce` with `MPI.SUM` return for 10 processes at position 0? (Hint: the sum of 1 to 10 is 55.)
8. In a 2 x 2 mesh, how many neighbours does the process in the top-left corner have? (Answer: 2)
9. Why does `scatter` fail if the list is shorter than the number of processes?
10. What is `Alltoall` used for, in one sentence?

### Answers
1. A number (0, 1, 2 ...) that identifies each process in a communicator.
2. Each process has its own rank, and the code uses `if rank == ...` to split the work.
3. `bcast` sends the same value to all processes. `scatter` sends different pieces of a list to each process.
4. `scatter`.
5. Both processes call `recv` first and wait for the other one to send, so nobody ever sends.
6. Change the order so one sends first and the other receives first, or use `sendrecv`.
7. 55 (the first element is 0 x 55 = 0, the second is 1 x 55 = 55, and so on).
8. 2 (one to the right and one below).
9. Each process must get exactly one item, so the list needs one item per process.
10. Every process sends a different piece to every other process, and receives a piece from each (a total exchange).

## Note on running
- Recipe 4.2 needs exactly 9 processes. Recipe 4.8 needs 10. Recipe 4.9 is set up for 4.
- Your teacher won't mark syntax, but you should be able to explain what each function does in easy words.
