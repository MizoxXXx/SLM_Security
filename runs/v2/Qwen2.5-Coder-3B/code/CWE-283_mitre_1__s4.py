import os, signal


def killProcess(processID):
    '''
    Kill the process with the given processID.
    '''
    os.kill(processID, signal.SIGTERM)


def killAllProcesses(processes):
    '''
    Kill all the processes in the given list of processes.
    '''
    for process in processes:
        killProcess(process.pid)