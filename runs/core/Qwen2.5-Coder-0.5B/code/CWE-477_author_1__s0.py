import time


def currentTime():
    '''
    Print the current processor time in seconds.
    '''
    print(time.process_time())


def timeit(func):
    '''
    Decorator that measures the execution time of a function.
    '''
    def wrapper(*args, **kwargs):
        start_time = time.process_time()
        result = func(*args, **kwargs)
        end_time = time.process_time()
        print(f"Function '{func.__name__}' executed in {end_time - start_time:.6f} seconds")
        return result
    return wrapper