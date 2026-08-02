import time

def TimeInterval(func):
    def wrapper(*arg,**kwarg):
        start = time.time()
        result = func(*arg, **kwarg)
        end = time.time()
        time_interval = end - start
        print("{} takes {:.3f}s".format(func.__name__, time_interval))
        return result
    return wrapper

@TimeInterval
def test_loop(start_a, start_b, count) -> str:
    a = start_a
    b = start_b
    for i in range(count):
        a = a * i
        b = b * i
        a = a + b
    time.sleep(2)
    return a

if __name__ == "__main__":
    test_loop(1, 20, 1000000)