import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.safe_load(f)


def yaml_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable into the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_dump_all(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data variable into the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump_all(data, f)

