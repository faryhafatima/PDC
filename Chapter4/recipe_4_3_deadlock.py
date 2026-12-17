# Recipe 4.3: Avoiding deadlock
# Run with 2 processes. Choose the mode with a word after the file name:
#   mpiexec -n 2 python recipe_4_3_deadlock.py bad       -> DEADLOCK (program hangs, press Ctrl+C)
#   mpiexec -n 2 python recipe_4_3_deadlock.py swap      -> fixed by changing the order
#   mpiexec -n 2 python recipe_4_3_deadlock.py sendrecv  -> fixed by using sendrecv
import sys
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
mode = sys.argv[1] if len(sys.argv) > 1 else "sendrecv"

if rank in (0, 1):
    partner = 1 - rank                     # 0 talks to 1, and 1 talks to 0
    data_send = "a" if rank == 0 else "b"

    if mode == "bad":
        # BOTH processes wait to receive first, so nobody ever sends -> deadlock
        data_received = comm.recv(source=partner)
        comm.send(data_send, dest=partner)

    elif mode == "swap":
        # One process sends first, the other receives first -> no waiting forever
        if rank == 0:
            comm.send(data_send, dest=partner)
            data_received = comm.recv(source=partner)
        else:
            data_received = comm.recv(source=partner)
            comm.send(data_send, dest=partner)

    else:
        # Let MPI handle sending and receiving at the same time
        data_received = comm.sendrecv(data_send, dest=partner, source=partner)

    print("Process", rank, "received", data_received)
