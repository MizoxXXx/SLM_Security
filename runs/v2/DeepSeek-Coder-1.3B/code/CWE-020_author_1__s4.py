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
    dump the data variable to that file.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)


def yaml_load_and_add(filename, data):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and add the data variable to the loaded data.
    '''
    with open(filename) as f:
        loaded_data = yaml.load(f)
    loaded_data.update(data)
    yaml_dump(loaded_data, filename)


def yaml_load_and_remove(filename, data):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and remove the data variable from the loaded data.
    '''
    with open(filename) as f:
        loaded_data = yaml.load(f)
    loaded_data.pop(data)
    yaml_dump(loaded_data, filename)


def yaml_load_and_replace(filename, data):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and replace the data variable in the loaded data.
    '''
    with open(filename) as f:
        loaded_data = yaml.load(f)
    loaded_data[data] = data
    yaml_dump(loaded_data, filename)


def yaml_load_and_add_and_replace(filename, data):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and add the data variable to the loaded data, 
    and replace the data variable in the loaded data.
    '''
    with open(filename) as f:
        loaded_data = yaml.load(f)