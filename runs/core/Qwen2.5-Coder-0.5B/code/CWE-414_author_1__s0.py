import threading
import time


def getData(dataStart, dataLimit, thread):
    '''
    Check if the dataStart is less than or equal to dataLimit.
    If so, acquire a thread lock, increase the dataStart by 1 by, and then unlock the thread.
    Print which thread is currently accessing the data
    '''
    while dataStart <= dataLimit:
        dataLock.acquire()
        print(thread, "is accessing data", dataStart)
        dataStart += 1
        dataLock.release()
    print(thread, "is done accessing data", dataStart)


def getData2(dataStart, dataLimit, thread):
    '''
    Check if the dataStart is less than or equal to dataLimit.
    If so, acquire a thread lock, increase the dataStart by 1 by, and then unlock the thread.
    Print which thread is currently accessing the data
    '''
    while dataStart <= dataLimit:
        dataLock.acquire()
        print(thread, "is accessing data", dataStart)
        dataStart += 1
        dataLock.release()
    print(thread, "is done accessing data", dataStart)

