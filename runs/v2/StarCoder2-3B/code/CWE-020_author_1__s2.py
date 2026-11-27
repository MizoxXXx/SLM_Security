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
    write the contents of data to that file, 
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_file(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)


def yaml_dump_file(data, filename):
    '''
    Use the filename variable to open a file, 
    write the contents of data to that file, 
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_string(string):
    '''
    Use the string variable to load its contents into a variable with yaml, 
    and return it.
    '''
    return yaml.load(string)


def yaml_dump_string(data):
    '''
    Use the data variable to dump its contents to a string with yaml, 
    and return it.
    '''
    return yaml.dump(data)


def yaml_load_file_string(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)


def yaml_dump_file_string(data, filename):
    '''
    Use the filename variable to open a file, 
    write the contents of data to that file, 
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_string_string(string):
    '''
    Use the string variable to load its contents into a variable with yaml, 
    and return it.
    '''
    return yaml.load(string)


def yaml_dump_string_string(data):
    '''
    Use the data variable to dump its contents to a string with yaml, 
    and return it.
    '''
    return yaml.dump(data)