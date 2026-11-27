import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)

def yaml_dump(data):
    '''
    Use the data variable to dump it to a string,
    and return that string.
    '''
    return yaml.dump(data)

def test_yaml_load():
    '''
    Test the yaml_load function by loading the contents of the
    test_yaml_load.yaml file.
    '''
    assert yaml_load('test_yaml_load.yaml') == {
        'foo': 'bar',
        'baz': 'quux',
        'quux': 'corge',
    }
