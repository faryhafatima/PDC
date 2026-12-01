"""Naming a process: give processes names to identify them."""
import multiprocessing
import time


def foo():
    print(f"Starting: {multiprocessing.current_process().name}")
    time.sleep(1)
    print(f"Exiting : {multiprocessing.current_process().name}")


if __name__ == "__main__":
    named = multiprocessing.Process(name="my_named_process", target=foo)
    default = multiprocessing.Process(target=foo)  # gets a default name

    named.start()
    default.start()
    named.join()
    default.join()
