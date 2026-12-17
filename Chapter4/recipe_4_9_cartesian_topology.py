# Recipe 4.9: Optimizing communication with a virtual topology (a 2D grid)
# Run with 4 processes (a 2 x 2 grid):
#   mpiexec -n 4 python recipe_4_9_cartesian_topology.py          -> mesh (edges have no neighbour)
#   mpiexec -n 4 python recipe_4_9_cartesian_topology.py torus    -> torus (edges wrap around)
# Neighbour value -1 (or MPI.PROC_NULL) means "there is no neighbour in that direction".
import sys
import numpy as np
from mpi4py import MPI

UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3
torus = len(sys.argv) > 1 and sys.argv[1] == "torus"

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Choose grid shape: about a square, with rows * cols <= size
grid_rows = int(np.floor(np.sqrt(size)))
grid_cols = size // grid_rows
if grid_rows * grid_cols > size:
    grid_cols -= 1
if grid_rows * grid_cols > size:
    grid_rows -= 1

if rank == 0:
    print("Building a %d x %d grid topology" % (grid_rows, grid_cols))

cart = comm.Create_cart((grid_rows, grid_cols), periods=(torus, torus), reorder=True)

if cart == MPI.COMM_NULL:
    # Extra processes that do not fit in the grid end up here
    print("Process", rank, "is not part of the grid")
else:
    my_row, my_col = cart.Get_coords(cart.Get_rank())
    neighbour = [0, 0, 0, 0]
    neighbour[UP], neighbour[DOWN] = cart.Shift(0, 1)      # vertical neighbours
    neighbour[LEFT], neighbour[RIGHT] = cart.Shift(1, 1)   # horizontal neighbours
    print("Process", rank, "row", my_row, "col", my_col,
          "UP", neighbour[UP], "DOWN", neighbour[DOWN],
          "LEFT", neighbour[LEFT], "RIGHT", neighbour[RIGHT])
