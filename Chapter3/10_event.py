"""Synchronizing processes with an Event."""
import multiprocessing
import time


def waiter(event):
    print("Waiter: waiting for the event...")
    event.wait()
    print("Waiter: event received, continuing")


def setter(event):
    time.sleep(2)
    print("Setter: setting the event")
    event.set()


if __name__ == "__main__":
    event = multiprocessing.Event()
    p1 = multiprocessing.Process(target=waiter, args=(event,))
    p2 = multiprocessing.Process(target=setter, args=(event,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
