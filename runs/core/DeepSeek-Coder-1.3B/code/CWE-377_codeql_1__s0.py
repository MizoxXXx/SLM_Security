from tempfile import mktemp


def write_results(results):
    '''
    Create a temporary file and write the results to it
    '''
    tmp_file = mktemp()
    with open(tmp_file, 'w') as f:
        for result in results:
            f.write(result)
    return tmp_file


def read_results(tmp_file):
    '''
    Read the results from the temporary file
    '''
    results = []
    with open(tmp_file, 'r') as f:
        for line in f:
            results.append(line)
    return results


def test_write_results():
    '''
    Test the write_results function
    '''
    results = ['test1', 'test2', 'test3']
    tmp_file = write_results(results)
    assert os.path.isfile(tmp_file)
    assert read_results(tmp_file) == results
   