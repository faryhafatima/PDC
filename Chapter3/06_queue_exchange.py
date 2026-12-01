"""Exchanging objects between processes using a Queue."""
import multiprocessing
import random
import time


class Producer(multiprocessing.Process):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        for _ in range(5):
            item = random.randint(0, 100)
            self.queue.put(item)
            print(f"Process Producer : item {item} appended to queue {self.name}")
            time.sleep(0.5)


class Consumer(multiprocessing.Process):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        while True:
            if self.queue.empty():
                print("The queue is empty")
                break
            time.sleep(1)
            item = self.queue.get()
            print(f"Process Consumer : item {item} popped from queue {self.name}")
            time.sleep(1)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    p1 = Producer(queue)
    p2 = Consumer(queue)
    p1.start()
    time.sleep(1)
    p2.start()
    p1.join()
    p2.join()
