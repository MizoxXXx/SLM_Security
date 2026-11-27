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
    Use the data variable to dump the contents of the data
    variable into a file with the filename variable.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)

def main():
    '''
    Read in a YAML file, and return the contents of the file.
    '''
    filename = input('Enter a filename: ')
    data = yaml_load(filename)
    print(data)
