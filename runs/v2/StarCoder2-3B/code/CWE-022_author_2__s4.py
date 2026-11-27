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
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return data

def get_data_from_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return data.decode("utf-8")

def get_data_from_url_as_json(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data.decode("utf-8"))

def get_data_from_url_as_json_pretty(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.dumps(json.loads(data.decode("utf-8")), indent=4)

def get_data_from_url_as_json_pretty_as_string(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.dumps(json.loads(data.decode("utf-8")), indent=4)

def get_data_from_url_as_json_pretty_as_string_as_file(url, filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    with open(filename, "w") as f:
        f.write(json.dumps(json.loads(data.decode("utf-8")), indent=4))

def get_data_from_url_as_json_pretty_as_string_as_file_as_string(url, filename):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
   