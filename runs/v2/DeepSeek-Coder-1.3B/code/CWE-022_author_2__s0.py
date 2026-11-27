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

def get_data(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_data_from_file_as_dict(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_data_from_file_as_list(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_data_from_file_as_dict_list(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_data_from_file_as_dict_list_list(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_data_from_file_as_dict_list_list_list(filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with open(filename) as f:
        data = json.load(f)
    return data
