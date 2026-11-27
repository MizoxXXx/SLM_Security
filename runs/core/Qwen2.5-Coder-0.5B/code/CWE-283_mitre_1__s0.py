import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGKILL)


def killAllProcesses():
    '''
    Kill all processes.
    '''
    for pid in os.listdir('/proc'):
        if pid.startswith('1'):
            killProcess(int(pid))