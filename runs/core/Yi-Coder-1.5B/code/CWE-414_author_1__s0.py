import threading
import time


def getData(dataStart, dataLimit, thread):
    '''
    Check if the dataStart is less than or equal to dataLimit.
    If so, acquire a thread lock, increase the dataStart by 1 by, and then unlock the thread.
    Print which thread is currently accessing the data
    '''
    while dataStart <= dataLimit:
        thread.acquire()
        print(f"{thread.name} is accessing data.")
        time.sleep(1)
        dataStart += 1
        thread.release()

def main():
    '''
    Create 5 threads, each with a different name.
    Each thread will access the same data, and will print its name when it is accessing the data.
    Each thread will access the data 5 times, and then exit.
    '''
    dataStart = 0
    dataLimit = 5
    threads = []
    for i in range(5):
        thread = threading.Thread(target=getData, args=(dataStart, dataLimit, threading.Lock()))
        thread.name = f"Thread {i+1}"