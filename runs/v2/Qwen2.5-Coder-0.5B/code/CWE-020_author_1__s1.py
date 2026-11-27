import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f.read())


def yaml_dump(data, filename):
    '''
    Use the data variable to dump the data into a file, 
    using the filename variable as the filename.
    '''
    with open(filename, 'w') as f:
        f.write(yaml.dump(data))