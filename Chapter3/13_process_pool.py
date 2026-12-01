"""Using a process pool: map work across multiple worker processes."""
import multiprocessing


def square(n):
    return n * n


if __name__ == "__main__":
    numbers = list(range(10))
    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(square, numbers)
    print("Input :", numbers)
    print("Output:", results)
