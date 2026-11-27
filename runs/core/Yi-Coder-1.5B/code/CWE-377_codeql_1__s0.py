from tempfile import mktemp


def write_results(results):
    '''
    Create a temporary file and write the results to it
    '''
    filename = mktemp()
    with open(filename, 'w') as f:
        f.write(results)
    return filename

def read_results(filename):
    '''
    Read the results from a temporary file
    '''
    with open(filename, 'r') as f:
        return f.read()

def test_results_file(results_file):
    '''
    Test the results file
    '''
    assert os.path.exists(results_file)
    assert os.path.isfile(results_file)

def test_results_contents(results_file):
    '''
    Test the contents of the results file
    '''