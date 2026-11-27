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

def get_data_from_file_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file_url_with_params(url, params):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url, params) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file_url_with_params_and_headers(url, params, headers):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url, params, headers) as url:
        data = json.loads(url.read().decode())
    return data

def get_data_from_file_url_with_params_and_headers_and_cookies(url, params, headers, cookies):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url, params, headers, cookies) as url:
        data = json.loads(url.read().decode())
    return data
