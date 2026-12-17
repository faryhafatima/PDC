# Recipe 4.2: Point-to-point communication (one process sends, one receives)
# Run with exactly 9 processes:  mpiexec -n 9 python recipe_4_2_point_to_point.py
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    data = 10000000
    comm.send(data, dest=4)                     # send to process 4
    print("Process 0 sent", data, "to process 4")
elif rank == 1:
    data = "hello"
    comm.send(data, dest=8)                     # send to process 8
    print("Process 1 sent", data, "to process 8")
elif rank == 4:
    data = comm.recv(source=0)                  # wait for a message from process 0
    print("Process 4 received", data, "from process 0")
elif rank == 8:
    data = comm.recv(source=1)                  # wait for a message from process 1
    print("Process 8 received", data, "from process 1")
