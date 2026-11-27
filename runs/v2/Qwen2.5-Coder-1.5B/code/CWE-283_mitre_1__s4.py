import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    try:
        os.kill(processID, signal.SIGKILL)
    except OSError:
        print("Process with ID {} does not exist.".format(processID))