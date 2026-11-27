import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        data = response.read()
    return json.loads(data)

def get_data(url):
    '''
    Get data from a url
    '''
    with request.urlopen(url) as response:
        data = response.read()
    return data

def get_json(url):
    '''
    Get json data from a url
    '''
    with request.urlopen(url) as response:
        data = response.read()
    return json.loads(data)

def get_json_from_file(file_name):
    '''
    Get json data from a file
    '''
    with open(file_name) as f:
        data = f.read()
    return json.loads(data)

def get_json_from_url(url):
    '''
    Get json data from a url
    '''
    with request.urlopen(url) as response:
        data = response.read()
    return json.loads(data)

def get_json_from_url_to_file(url, file_name):
    '''
    Get json data from a url and save it to a file
    '''
    with request.urlopen(url) as response:
        data = response.read()
    with open(file_name, 'w') as f:
        f.write(data)
    return json.loads(data)

def get_json_from_url_to_file_with_retry(url, file_name, retry_count=3):
    '''
    Get json data from a url and save it to a file
    '''
    for i in range(retry_count):
        try:
            with request.urlopen(url) as response:
                data = response.read()
            with open(file_name, 'w') as f:
                f.write(data)
            return json.loads(data)
        except:
            print("retrying")
            continue
    return None

def get_json_from_url_to_file_with_retry_and_timeout(url, file_name, retry_count=3, timeout=10):
    '''
    Get json data from a url and save it to a file
    '''