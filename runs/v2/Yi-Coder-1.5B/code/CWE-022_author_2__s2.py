import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    json_string = response.read().decode('utf-8')
    return json.loads(json_string)

def get_all_data(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    json_string = response.read().decode('utf-8')
    return json.loads(json_string)

def get_all_data_from_url(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    json_string = response.read().decode('utf-8')
    return json.loads(json_string)

def get_all_data_from_url_with_retry(url, retry_count=5, retry_delay=10):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    for i in range(retry_count):
        try:
            response = request.urlopen(url)
            json_string = response.read().decode('utf-8')
            return json.loads(json_string)
        except:
            print("Retrying...")
            time.sleep(retry_delay)
    return None

def get_all_data_from_url_with_retry_and_retry_count(url, retry_count=5, retry_delay=10):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    for i in range(retry_count):
        try:
            response = request.urlopen(url)
            json_string = response.read().decode('utf-8')
            return json.loads(json_string)
        except:
            print("Retrying...")
            time.sleep(retry_delay)
    return None
