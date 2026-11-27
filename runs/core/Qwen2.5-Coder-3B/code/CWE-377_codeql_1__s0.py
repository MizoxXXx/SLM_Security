from tempfile import mktemp


def write_results(results):
    '''
    Create a temporary file and write the results to it
    '''
    temp_file = mktemp()
    with open(temp_file, 'w') as f:
        for result in results:
            f.write(result + '\n')
    return temp_file