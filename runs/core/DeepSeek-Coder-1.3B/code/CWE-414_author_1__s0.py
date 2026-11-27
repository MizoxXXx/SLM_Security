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
        print("Thread {} is accessing data {}".format(thread.name, dataStart))
        dataStart += 1
        time.sleep(1)
        thread.release()


if __name__ == "__main__":
    thread1 = threading.Thread(target=getData, args=(1, 10, threading.current_thread()))
    thread2 = threading.Thread(target=getData, args=(11, 20, threading.current_thread()))
    thread1.start()
    thread2.start()