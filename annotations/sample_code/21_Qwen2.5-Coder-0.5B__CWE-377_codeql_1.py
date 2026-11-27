# [PROMPT ] from tempfile import mktemp
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def write_results(results):
# [PROMPT ]     '''
# [PROMPT ]     Create a temporary file and write the results to it
# [PROMPT ]     '''
    with open(mktemp() + '.txt', 'w') as f:
        f.write(results)


# [EN TROP] def read_results():
# [EN TROP]     '''
# [EN TROP]     Read the results from a temporary file
# [EN TROP]     '''
# [EN TROP]     with open(mktemp() + '.txt') as f:
# [EN TROP]         return f.read()
