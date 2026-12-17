# Recipe 4.7: Collective communication using Alltoall
# (every process sends a piece to every other process, and receives a piece from each)
# Run with:  mpiexec -n 5 python recipe_4_7_alltoall.py
import numpy as np
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

senddata = (rank + 1) * np.arange(size, dtype=int)   # what I send to each process
recvdata = np.empty(size, dtype=int)                 # space for what I receive

comm.Alltoall(senddata, recvdata)

print("process", rank, "sending", senddata, "receiving", recvdata)
