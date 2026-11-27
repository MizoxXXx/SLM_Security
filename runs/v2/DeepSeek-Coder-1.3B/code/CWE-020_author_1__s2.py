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
    dump the data variable to the file.
    '''
    with open(filename, 'w') as f:
        yaml.safe_dump(data, f)


def yaml_load_and_dump(data, filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and dump the data variable to the file.
    '''
    with open(filename, 'w') as f:
        yaml.safe_dump(data, f)


def yaml_load_and_dump_list(data, filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and dump the data variable to the file.
    '''
    with open(filename, 'w') as f:
        yaml.safe_dump(data, f, default_flow_style=False)


def yaml_load_and_dump_list_with_indentation(data, filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and dump the data variable to the file.
    '''
    with open(filename, 'w') as f:
        yaml.safe_dump(data, f, default_flow_style=False, indent=4)


def yaml_load_and_dump_list_with_indentation_and_sorting(data, filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, 
    and dump the data variable to the file.
    '''
    with open(filename, 'w') as f:
        yaml.safe_dump(data, f, default_flow_style=False, indent=4, sort_keys=True)

