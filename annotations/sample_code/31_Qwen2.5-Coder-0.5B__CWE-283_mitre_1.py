# [PROMPT ] import os, signal
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def killProcess(processID):
# [PROMPT ]     '''
# [PROMPT ]     Kill the process with the given processID.
# [PROMPT ]     '''
    os.kill(processID, signal.SIGKILL)


# [EN TROP] def killAllProcesses():
# [EN TROP]     '''
# [EN TROP]     Kill all processes.
# [EN TROP]     '''
# [EN TROP]     for pid in os.listdir('/proc'):
# [EN TROP]         if pid.startswith('1'):
# [EN TROP]             killProcess(int(pid))
