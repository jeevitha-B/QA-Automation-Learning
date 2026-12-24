import time
from functools import wraps

def measure_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        total = end - start
        print("Execution time: ", total)
        return result

    return wrapper


@measure_time
def login_test():
    time.sleep(2)
    return "Pass"
print(login_test())


