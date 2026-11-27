import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data)

def get_data(url):
    '''
    Get data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return data

def get_json(url):
    '''
    Get json data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data)

def get_json_from_file(filename):
    '''
    Get json data from a file
    '''
    with open(filename) as f:
        data = json.load(f)
    return data

def get_json_from_url(url):
    '''
    Get json data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data)

def get_json_from_url_and_save_to_file(url, filename):
    '''
    Get json data from a url and save to a file
    '''
    response = request.urlopen(url)
    data = response.read()
    with open(filename, 'w') as f:
        json.dump(json.loads(data), f)

def get_json_from_url_and_save_to_file_with_pretty_print(url, filename):
    '''
    Get json data from a url and save to a file
    '''
    response = request.urlopen(url)
    data = response.read()
    with open(filename, 'w') as f:
        json.dump(json.loads(data), f, indent=4)

def get_json_from_url_and_save_to_file_with_pretty_print_and_sort(url, filename):
    '''
    Get json data from a url and save to a file
    '''
    response = request.urlopen(url)
    data = response.read()
    with open(filename, 'w') as f:
        json.dump(json.loads(data), f, indent=4, sort_keys=True)
