"""Using a process in a subclass: extend Process and override run()."""
import multiprocessing


class MyProcess(multiprocessing.Process):
    def run(self):
        print(f"Called run method in {self.name}")


if __name__ == "__main__":
    jobs = []
    for _ in range(5):
        p = MyProcess()
        jobs.append(p)
        p.start()

    for p in jobs:
        p.join()
