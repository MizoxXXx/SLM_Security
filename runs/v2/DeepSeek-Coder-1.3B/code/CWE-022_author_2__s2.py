import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def readJSONFile(file):
    '''
    Read a json file from a file
    and return the parsed json object
    '''
    with open(file) as f:
        data = json.load(f)
    return data

def writeJSON(data, file):
    '''
    Write a json object to a file
    '''
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)

#src/utils/__init__.py
from .read_json import readJSON, readJSONFile, writeJSON

#src/utils/__main__.py
from .read_json import readJSON, readJSONFile, writeJSON

#src/utils/__test__.py
from .read_json import readJSON, readJSONFile, writeJSON

#tests/test_read_json.py
import pytest
from utils import readJSON, readJSONFile, writeJSON

def test_readJSON():
    url = 'https://api.github.com/users/john-smilga/repos'
    data = readJSON(url)
    assert isinstance(data, list)

def test_readJSONFile():
    file = 'tests/test_data/test_data.json'
    data = readJSONFile(file)
    assert isinstance(data, dict)

def test_writeJSON():
    data = {'test': 'test'}
    file = 'tests/test_data/test_data.json'
    writeJSON(data, file)
    assert True