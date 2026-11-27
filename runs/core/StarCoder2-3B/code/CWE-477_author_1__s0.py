import time


def currentTime():
    '''
    Print the current processor time in seconds.
    '''
    return time.time()


def printTime(time):
    '''
    Print the time in seconds in a human readable format.
    '''
    time = int(time)
    hours = time // 3600
    minutes = (time - hours * 3600) // 60
    seconds = time - hours * 3600 - minutes * 60
    print(f'{hours}h {minutes}m {seconds}s')


def printTimeDiff(start, end):
    '''
    Print the difference between two times in seconds in a human readable format.
    '''
    printTime(end - start)


def printTimeDiffWithStart(start, end):
    '''
    Print the difference between two times in seconds in a human readable format.
    '''
    printTime(end - start)