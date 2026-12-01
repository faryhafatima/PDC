"""Synchronizing processes with a Lock."""
import multiprocessing


def task(lock, i):
    lock.acquire()
    try:
        print(f"Process {i} has the lock")
    finally:
        lock.release()


if __name__ == "__main__":
    lock = multiprocessing.Lock()
    procs = [multiprocessing.Process(target=task, args=(lock, i)) for i in range(5)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
