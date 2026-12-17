# Recipe 4.1: Using the mpi4py module (Hello from every process)
# Run with:  mpiexec -n 5 python recipe_4_1_mpi_hello.py
from mpi4py import MPI

comm = MPI.COMM_WORLD        # the group of all processes (the "communicator")
rank = comm.Get_rank()       # my number: 0, 1, 2, ...
size = comm.Get_size()       # total number of processes

print("Hello world from process", rank, "of", size)
