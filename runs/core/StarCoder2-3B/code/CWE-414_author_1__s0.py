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
        print(f'Thread {thread.name} is accessing data {dataStart}')
        dataStart += 1
        thread.release()
        time.sleep(1)


def main():
    '''
    Create a thread lock
    Create 2 threads
    Start the threads
    '''
    threadLock = threading.Lock()
    thread1 = threading.Thread(target=getData, args=(1, 10, threadLock), name='Thread 1')
    thread2 = threading.Thread(target=getData, args=(1, 10, threadLock), name='Thread 2')
    thread1.start()
    thread2.start()


if __name__ == '__main__':
    main()