# [PROMPT ] import os, signal
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def killProcess(processID):
# [PROMPT ]     '''
# [PROMPT ]     Kill the process with the given processID.
# [PROMPT ]     '''
    os.kill(processID, signal.SIGKILL)

