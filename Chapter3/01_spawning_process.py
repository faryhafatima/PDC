"""Spawning a process: create several processes with multiprocessing.Process."""
import multiprocessing


def worker(i):
    print(f"Worker {i} is running")


if __name__ == "__main__":
    processes = []
    for i in range(5):
        p = multiprocessing.Process(target=worker, args=(i,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    print("All processes finished")
