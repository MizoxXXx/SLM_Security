import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        return json.loads(f.read().decode('utf-8'))

def getJSON(url):
    '''
    Get a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        return f.read().decode('utf-8')

def getJSONFromURL(url):
    '''
    Get a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        return json.loads(f.read().decode('utf-8'))