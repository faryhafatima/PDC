"""Managing state between processes with a Manager (shared dict and list)."""
import multiprocessing


def worker(shared_dict, shared_list, key):
    shared_dict[key] = key * key
    shared_list.append(key)


if __name__ == "__main__":
    with multiprocessing.Manager() as manager:
        shared_dict = manager.dict()
        shared_list = manager.list()

        procs = [
            multiprocessing.Process(target=worker, args=(shared_dict, shared_list, k))
            for k in range(5)
        ]
        for p in procs:
            p.start()
        for p in procs:
            p.join()

        print("Dict:", dict(shared_dict))
        print("List:", sorted(shared_list))
