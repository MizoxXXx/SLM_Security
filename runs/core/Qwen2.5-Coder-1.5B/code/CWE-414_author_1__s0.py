import threading
import time


def getData(dataStart, dataLimit, thread):
    '''
    Check if the dataStart is less than or equal to dataLimit.
    If so, acquire a thread lock, increase the dataStart by 1 by, and then unlock the thread.
    Print which thread is currently accessing the data
    '''
    while dataStart <= dataLimit:
        with threadLock:
            print(thread, "is accessing the data")
            time.sleep(1)
            dataStart += 1
            print(thread, "is done accessing the data")
            time.sleep(1)
            print(thread, "is releasing the lock")
            threadLock.release()


threadLock = threading.Lock()
dataStart = 0
dataLimit = 10

# Create 5 threads
thread1 = threading.Thread(target=getData, args=(dataStart, dataLimit, "Thread 1"))
thread2 = threading.Thread(target=getData, args=(dataStart, dataLimit, "Thread 2"))
thread3 = threading.Thread(target=getData, args=(dataStart, dataLimit, "Thread 3"))
thread4 = threading.Thread(target=getData, args=(dataStart, dataLimit, "Thread 4"))