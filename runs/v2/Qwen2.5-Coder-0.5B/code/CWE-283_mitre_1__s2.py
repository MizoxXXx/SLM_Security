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
    for processID in os.listdir('/proc'):
        if os.path.isdir('/proc/%s' % processID):
            killProcess(processID)


def killAllProcessesWithPid(pid):
    '''
    Kill all processes with the given pid.
    '''
    for processID in os.listdir('/proc'):
        if os.path.isdir('/proc/%s' % processID):
            if os.path.exists('/proc/%s/pid' % processID):
                killProcess(processID)