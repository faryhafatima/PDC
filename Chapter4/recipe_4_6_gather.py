# Recipe 4.6: Collective communication using gather
# (every process sends one value to the root, and the root collects them in a list)
# Run with:  mpiexec -n 5 python recipe_4_6_gather.py
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

data = (rank + 1) ** 2                       # each process makes its own number
gathered = comm.gather(data, root=0)         # only the root gets the list back

if rank == 0:
    print("rank 0 collected:", gathered)     # e.g. [1, 4, 9, 16, 25]
