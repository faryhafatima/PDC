# Recipe 4.8: The reduction operation (combine all arrays with SUM on the root)
# Run with 10 processes:  mpiexec -n 10 python recipe_4_8_reduce.py
import numpy as np
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
array_size = 10

senddata = (rank + 1) * np.arange(array_size, dtype=np.int64)
recvdata = np.zeros(array_size, dtype=np.int64)

comm.Reduce(senddata, recvdata, root=0, op=MPI.SUM)  # add the arrays element by element

if rank == 0:
    print("after Reduce (SUM) on root:", recvdata)   # [0 55 110 ... 495] for 10 processes
