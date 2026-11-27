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
            dataStart += 1
            print(f'Thread {thread} is accessing data {dataStart}')


threadLock = threading.Lock()
dataStart = 0
dataLimit = 10
thread1 = threading.Thread(target=getData, args=(dataStart, dataLimit, 1))
thread2 = threading.Thread(target=getData, args=(dataStart, dataLimit, 2))

thread1.start()
thread2.start()

thread1.join()
thread2.join()