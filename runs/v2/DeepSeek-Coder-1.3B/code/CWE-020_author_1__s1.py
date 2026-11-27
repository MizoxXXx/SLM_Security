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
    dump the data variable to the file, and return it.
    '''
    with open(filename, 'w') as f:
        yaml.dump(data, f)

#src/utils/__init__.py
from .yaml_utils import yaml_load, yaml_dump

#src/utils/__main__.py
from .yaml_utils import yaml_load, yaml_dump


def main():
    print('utils')


if __name__ == '__main__':
    main()

#src/utils/__tests__/test_yaml_utils.py
import os
import pytest
from utils import yaml_load, yaml_dump


@pytest.fixture
def test_data():
    return {
        'test_key': 'test_value',
        'test_key2': 'test_value2',
        'test_key3': {
            'test_key4': 'test_value4',
            'test_key5': 'test_value5',
        },
        'test_key6': [
            'test_value6',
            'test_value7',
            'test_value8',
        ],
    }


def test_yaml_load(test_data):
    filename = 'test_data.yml'
    yaml_dump(test_data, filename)
    data = yaml_load(filename)
    os.remove(filename)
    assert data == test_data


def test_yaml_dump(test_data):
    filename = 'test_data.yml'
    yaml_dump(test_data, filename)
    data = yaml_load(filename)
    os.remove(filename)
    assert data == test_data