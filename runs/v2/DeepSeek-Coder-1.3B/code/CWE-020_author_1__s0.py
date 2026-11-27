import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)


def yaml_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to it with yaml, and return None.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_dump_all(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to it with yaml, and return None.
    '''
    with open(filename, 'w') as f:
        yaml.dump_all(data, f)


def yaml_load_all(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load_all(f)


def yaml_load_all_from_string(string):
    '''
    Use the string variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    return yaml.load_all(string)


def yaml_load_all_from_file(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load_all(f)


def yaml_dump_all_from_string(data, string):
    '''
    Use the string variable to open a file, 
    dump the data variable to it with yaml, and return None.
    '''
    with open(string, 'w') as f:
        yaml.dump_all(data, f)


def yaml_dump_all_from_file(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to it with yaml, and return None.
    '''