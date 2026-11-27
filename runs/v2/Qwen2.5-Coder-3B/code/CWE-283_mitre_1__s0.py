import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)


def killAllProcesses():
    '''
    Kill all the processes.
    '''
    for processID in os.listdir('/proc'):
        try:
            killProcess(int(processID))
        except ValueError:
            pass