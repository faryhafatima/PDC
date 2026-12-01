"""Synchronizing processes with a Semaphore (max 2 at a time)."""
import multiprocessing
import time


def task(sem, i):
    with sem:
        print(f"Process {i} entered")
        time.sleep(1)
        print(f"Process {i} left")


if __name__ == "__main__":
    sem = multiprocessing.Semaphore(2)
    procs = [multiprocessing.Process(target=task, args=(sem, i)) for i in range(5)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
