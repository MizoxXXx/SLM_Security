from tempfile import mktemp


def write_results(results):
    '''
    Create a temporary file and write the results to it
    '''
    with open(mktemp() + '.txt', 'w') as f:
        f.write(results)


def read_results():
    '''
    Read the results from a temporary file
    '''
    with open(mktemp() + '.txt') as f:
        return f.read()