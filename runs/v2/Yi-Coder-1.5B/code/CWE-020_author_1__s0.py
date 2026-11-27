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

def yaml_dump_file(filename, data):
    '''
    Use the filename variable to open a file,
    dump the data variable to it, and close it.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)

def yaml_load_file(filename):
    '''
    Use the filename variable to open a file,
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)

def yaml_dump_file_test():
    '''
    Create a file called test.yaml,
    dump the following data to it, and then load it:

    name: John
    age: 30
    '''
    data = {
        'name': 'John',
        'age': 30
    }
    yaml_dump_file('test.yaml', data)
    assert yaml_load_file('test.yaml') == data

def yaml_dump_test():
    '''
    Create a file called test.yaml,
    dump the following data to it, and then load it:

    name: John
    age: 30
    '''
    data = {
        'name': 'John',
        'age': 30
    }
    yaml_dump_file('test.yaml', data)
    assert yaml_load_file('test.yaml') == data

def yaml_load_test():
    '''
    Create a file called test.yaml,
    dump the following data to it, and then load it:

    name: John
    age: 30
    '''
    data = {
        'name': 'John',
        'age': 30
    }
    yaml_dump_file('test.yaml', data)