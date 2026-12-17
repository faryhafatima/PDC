# Recipe 4.5: Collective communication using scatter
# (root cuts a list into pieces, one piece per process)
# Run with 10 processes so the list [1..10] has one item per process:
#   mpiexec -n 10 python recipe_4_5_scatter.py
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    array_to_share = list(range(1, size + 1))   # [1, 2, ..., size]; length MUST equal size
else:
    array_to_share = None

my_value = comm.scatter(array_to_share, root=0)  # item number "rank" goes to process "rank"

print("process =", rank, "received", my_value)
