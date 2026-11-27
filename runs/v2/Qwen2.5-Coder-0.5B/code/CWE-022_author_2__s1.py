import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        data = json.loads(response.read().decode('utf-8'))
    return data
def getJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        data = json.loads(response.read().decode('utf-8'))
    return data
def writeJSON(data, url):
    '''
    Write a json file to a url
    '''
    with open(url, 'w') as f:
        json.dump(data, f, indent=4)
def writeJSON(data, url):
    '''
    Write a json file to a url
    '''
    with open(url, 'w') as f:
        json.dump(data, f, indent=4)
def readJSONFile(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        data = json.loads(response.read().decode('utf-8'))
    return data
def writeJSONFile(data, url):
    '''
    Write a json file to a url
    '''
    with open(url, 'w') as f:
        json.dump(data, f, indent=4)