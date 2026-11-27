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

def get_data_from_file(file_name):
    '''
    Read a json file from a file
    and return the parsed json object
    '''
    with open(file_name) as json_file:
        data = json.load(json_file)
    return data

def get_data_from_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file(file_name):
    '''
    Read a json file from a file
    and return the parsed json object
    '''
    with open(file_name) as json_file:
        data = json.load(json_file)
    return data

def get_data_from_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file(file_name):
    '''
    Read a json file from a file
    and return the parsed json object
    '''
    with open(file_name) as json_file:
        data = json.load(json_file)
    return data

def get_data_from_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data
