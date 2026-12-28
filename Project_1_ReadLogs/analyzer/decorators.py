import time
from traceback import print_tb
from tracemalloc import start

def measure_time(func):
    def wrapper(*args , **kwards):
        start = time.time()
        result = func(*args , **kwards)
        end = time.time()
        print(f"Done in {end - start:.5f}s")
        return result
    return wrapper