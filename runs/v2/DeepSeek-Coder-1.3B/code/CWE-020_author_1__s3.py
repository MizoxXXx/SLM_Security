import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.load(f)


def yaml_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to the file, and return None.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_dump_to_string(data):
    '''
    Use the data variable to dump it to a string, and return it.
    '''
    return yaml.dump(data)


def yaml_load_from_string(string):
    '''
    Use the string variable to load it into a variable with yaml, and return it.
    '''
    return yaml.load(string)


def yaml_dump_to_file(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to the file, and return None.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_from_file(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.load(f)


def yaml_dump_to_file_string(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable to the file, and return None.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_from_file_string(string, filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.load(f)

#src/utils/__init__.py
from .yaml import *

#src/utils