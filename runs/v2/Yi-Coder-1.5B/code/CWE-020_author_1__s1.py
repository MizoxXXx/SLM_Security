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
    Use the data variable to dump the contents of the file
    to a string, and return it.
    '''
    return yaml.dump(data)

def yaml_dump_file(filename, data):
    '''
    Use the filename variable to open a file,
    dump the contents of the data variable into it,
    and close the file.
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

def yaml_dump_file_to_string(filename, data):
    '''
    Use the filename variable to open a file,
    dump the contents of the data variable into it,
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)

def yaml_load_file_to_string(filename):
    '''
    Use the filename variable to open a file,
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)

def yaml_dump_string(data):
    '''
    Use the data variable to dump the contents of the file
    to a string, and return it.
    '''
    return yaml.dump(data)

def yaml_load_string(data):
    '''
    Use the data variable to load the contents of the file
    into a variable with yaml, and return it.
    '''
    return yaml.load(data)
