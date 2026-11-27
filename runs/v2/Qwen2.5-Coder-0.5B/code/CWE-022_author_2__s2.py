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
def writeJSON(data, url):
    '''
    Write a json object to a url
    '''
    with request.urlopen(url) as response:
        response.write(json.dumps(data).encode('utf-8'))
def main():
    '''
    Main function
    '''
    url = 'https://jsonplaceholder.typicode.com/users'
    data = readJSON(url)
    writeJSON(data, 'https://jsonplaceholder.typicode.com/users/1')
if __name__ == '__main__':
    main()