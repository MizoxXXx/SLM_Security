import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        return json.loads(response.read().decode('utf-8'))

def getJSON(url):
    '''
    Get a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        return response.read().decode('utf-8')

def getJSONFromURL(url):
    '''
    Get a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        return response.read().decode('utf-8')