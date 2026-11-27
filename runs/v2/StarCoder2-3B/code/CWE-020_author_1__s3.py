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
    write the contents of the data variable to the file, 
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_dump_all(data, filename):
    '''
    Use the filename variable to open a file, 
    write the contents of the data variable to the file, 
    and close the file.
    '''
    with open(filename, 'w') as f:
        yaml.dump_all(data, f)


def yaml_load_all(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.load_all(f)


def yaml_load_all_safe(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename, 'r') as f:
        return yaml.load_all_safe(f)


def yaml_load_all_safe_constructor(loader, node):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    return loader.construct_yaml_map(node)


def yaml_load_all_safe_constructor_yaml_map(loader, node):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    return loader.construct_yaml_map(node)


def yaml_load_all_safe_constructor_yaml_seq(loader, node):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    return loader.construct_yaml_seq(node)


def yaml_load_all_safe_constructor_yaml_str(loader, node):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    return loader.construct_