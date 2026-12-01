"""Synchronizing processes with a Barrier (all wait for each other)."""
import multiprocessing
import time


def worker(barrier, i):
    time.sleep(i)
    print(f"Process {i} reached the barrier")
    barrier.wait()
    print(f"Process {i} passed the barrier")


if __name__ == "__main__":
    barrier = multiprocessing.Barrier(3)
    procs = [multiprocessing.Process(target=worker, args=(barrier, i)) for i in range(3)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
