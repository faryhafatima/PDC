# Recipe 4.4: Collective communication using a broadcast
# (one process sends the SAME value to every process)
# Run with:  mpiexec -n 10 python recipe_4_4_broadcast.py
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    variable_to_share = 100              # only the root (process 0) has the value
else:
    variable_to_share = None             # everyone else starts with nothing

variable_to_share = comm.bcast(variable_to_share, root=0)   # everyone gets 100

print("process =", rank, "variable shared =", variable_to_share)
