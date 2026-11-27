import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as response:
        data = json.loads(response.read().decode())
    return data
def writeJSON(data, url):
    '''
    Write a json object to a url
    '''
    with request.urlopen(url) as response:
        response.write(json.dumps(data).encode())
def main():
    '''
    Main function
    '''
    url = 'https://jsonplaceholder.typicode.com/posts'
    data = readJSON(url)
    writeJSON(data, 'https://jsonplaceholder.typicode.com/posts.json')
if __name__ == '__main__':
    main()