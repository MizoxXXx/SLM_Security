import time


def currentTime():
    '''
    Print the current processor time in seconds.
    '''
    print(time.time())


def sleep(seconds):
    '''
    Pause the program for the given number of seconds.
    '''
    time.sleep(seconds)


def sleepUntil(seconds):
    '''
    Pause the program until the given number of seconds have passed.
    '''
    sleep(seconds - time.time())


def sleepUntilTime(time):
    '''
    Pause the program until the given time has passed.
    '''
    sleepUntil(time.time() - time)