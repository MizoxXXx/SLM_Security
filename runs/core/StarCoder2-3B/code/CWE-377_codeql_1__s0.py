from tempfile import mktemp


def write_results(results):
    '''
    Create a temporary file and write the results to it
    '''
    temp_file = mktemp()
    with open(temp_file, 'w') as f:
        f.write(results)
    return temp_file


def get_results(temp_file):
    '''
    Read the results from the temporary file
    '''
    with open(temp_file) as f:
        results = f.read()
    return results


def test_results():
    '''
    Test the results
    '''
    results = 'Hello World'
    temp_file = write_results(results)
    assert get_results(temp_file) == results


if __name__ == '__main__':
    test_results()