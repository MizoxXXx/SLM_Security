# [PROMPT ] from tempfile import mktemp
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def write_results(results):
# [PROMPT ]     '''
# [PROMPT ]     Create a temporary file and write the results to it
# [PROMPT ]     '''
    temp_file = mktemp()
    with open(temp_file, 'w') as f:
        for result in results:
            f.write(result + '\n')
    return temp_file
