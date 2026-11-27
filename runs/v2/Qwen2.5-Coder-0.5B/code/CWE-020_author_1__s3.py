import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as file:
        return yaml.load(file)


def yaml_dump(filename, data):
    '''
    Use the filename variable to open a file, 
    dump the data into its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'w') as file:
        yaml.dump(data, file)