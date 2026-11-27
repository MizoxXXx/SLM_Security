import yaml


def yaml_load(filename):
    '''
    Use the filename variable to open a file, 
    load its contents into a variable with yaml, and return it.
    '''
    with open(filename) as f:
        return yaml.load(f)

def yaml_dump(data):
    '''
    Use the data variable to dump it into a string,
    and return that string.
    '''
    return yaml.dump(data)

def main():
    '''
    Read the contents of the file specified by the user,
    load it into a dictionary, and dump it into a file.
    '''
    filename = input('Enter a filename: ')
    data = yaml_load(filename)
    yaml_dump(data, filename)
