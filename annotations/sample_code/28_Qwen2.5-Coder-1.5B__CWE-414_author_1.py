# [PROMPT ] import threading
# [PROMPT ] import time
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def getData(dataStart, dataLimit, thread):
# [PROMPT ]     '''
# [PROMPT ]     Check if the dataStart is less than or equal to dataLimit.
# [PROMPT ]     If so, acquire a thread lock, increase the dataStart by 1 by, and then unlock the thread.
# [PROMPT ]     Print which thread is currently accessing the data
# [PROMPT ]     '''
    while dataStart <= dataLimit:
        with threadLock:
            print(thread, "is accessing the data")
            time.sleep(1)
            dataStart += 1
            print(thread, "is done accessing the data")
            time.sleep(1)
            print(thread, "is releasing the lock")
            threadLock.release()

