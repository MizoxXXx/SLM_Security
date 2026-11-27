import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        return json.loads(f.read().decode('utf-8'))

def printJSON(jsonObj):
    '''
    Print a json object
    '''
    print(json.dumps(jsonObj, indent=4, sort_keys=True))

def printJSONPretty(jsonObj):
    '''
    Print a json object in a pretty way
    '''
    print(json.dumps(jsonObj, indent=4, sort_keys=True))