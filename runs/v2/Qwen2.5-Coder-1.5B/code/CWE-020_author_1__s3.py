import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as file:
        data = yaml.load(file, Loader=yaml.FullLoader)
    return data


def yaml_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the data into the file, and return it.
    '''
    with open(filename, 'w') as file:
        yaml.dump(data, file)