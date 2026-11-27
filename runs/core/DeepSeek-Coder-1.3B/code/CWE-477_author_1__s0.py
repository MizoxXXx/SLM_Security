import time


def currentTime():
    '''
    Print the current processor time in seconds.
    '''
    print(time.process_time())


def currentTimeMillis():
    '''
    Print the current processor time in milliseconds.
    '''
    print(time.process_time() * 1000)


def currentTimeMicros():
    '''
    Print the current processor time in microseconds.
    '''
    print(time.process_time() * 1000000)


def currentTimeNanos():
    '''
    Print the current processor time in nanoseconds.
    '''
    print(time.process_time() * 1000000000)


def currentTimeSeconds():
    '''
    Print the current processor time in seconds.
    '''
    print(time.process_time())

