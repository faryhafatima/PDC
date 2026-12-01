"""Running a process in the background (daemon process)."""
import multiprocessing
import time


def foo():
    name = multiprocessing.current_process().name
    print(f"Starting {name}")
    time.sleep(3 if name == "background_process" else 1)
    print(f"Exiting {name}")


if __name__ == "__main__":
    background = multiprocessing.Process(name="background_process", target=foo)
    background.daemon = True  # dies when the main program ends

    no_background = multiprocessing.Process(name="NO_background_process", target=foo)
    no_background.daemon = False

    background.start()
    no_background.start()
    # The daemon is killed when main ends, so it may never print "Exiting".
