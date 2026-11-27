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

def writeJSON(data, filename):
    '''
    Write a json file to a file
    '''
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def readJSONFile(filename):
    '''
    Read a json file from a file
    and return the parsed json object
    '''
    with open(filename, 'r') as f:
        data = json.load(f)
        return data

def writeJSONFile(data, filename):
    '''
    Write a json file to a file
    '''
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)