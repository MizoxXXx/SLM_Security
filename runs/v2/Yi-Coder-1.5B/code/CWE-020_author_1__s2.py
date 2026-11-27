import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)

def yaml_dump(obj, filename):
    '''
    Use the filename variable to open a file,
    dump the contents of the object into it, and return it.
    '''
    with open(filename, 'w') as f:
        return yaml.dump(obj, f)

def yaml_load_all(filename):
    '''
    Use the filename variable to open a file,
    load its contents into a variable with yaml,
    and return it.
    '''
    with open(filename) as f:
        return yaml.load_all(f)

def yaml_dump_all(obj, filename):
    '''
    Use the filename variable to open a file,
    dump the contents of the object into it,
    and return it.
    '''
    with open(filename, 'w') as f:
        return yaml.dump_all(obj, f)

def yaml_load_all_with_path(filename):
    '''
    Use the filename variable to open a file,
    load its contents into a variable with yaml,
    and return it.
    '''
    with open(filename) as f:
        return yaml.load_all_with_path(f)

def yaml_dump_all_with_path(obj, filename):
    '''
    Use the filename variable to open a file,
    dump the contents of the object into it,
    and return it.
    '''
    with open(filename, 'w') as f:
        return yaml.dump_all_with_path(obj, f)

def yaml_load_with_path(filename):
    '''
    Use the filename variable to open a file,
    load its contents into a variable with yaml,
    and return it.
    '''
    with open(filename) as f:
        return yaml.load_with_path(f)
