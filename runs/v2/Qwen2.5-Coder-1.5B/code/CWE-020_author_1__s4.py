import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        data = yaml.load(f)
    return data


def yaml_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    dump the contents of the data variable into the file, 
    and return the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f, default_flow_style=False)
    return f