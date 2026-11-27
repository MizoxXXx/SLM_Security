# [PROMPT ] import re
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def checkNumber(number):
# [PROMPT ]     '''
# [PROMPT ]     Use regular expression to match lines with numbers
# [PROMPT ]     '''
    pattern = re.compile(r'\d+')
    return pattern.findall(number)

