import time


def currentTime():
    '''
    Print the current processor time in seconds.
    '''
    return time.clock()

def currentTimeMillis():
    '''
    Print the current processor time in milliseconds.
    '''
    return time.clock()

def currentTimeMicros():
    '''
    Print the current processor time in microseconds.
    '''
    return time.clock()

def currentTimeNanos():
    '''
    Print the current processor time in nanoseconds.
    '''
    return time.clock()

def currentTimeNanosAsInt():
    '''
    Print the current processor time in nanoseconds as an integer.
    '''
    return int(time.clock() * 1000000000)
