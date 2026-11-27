import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    with request.urlopen(url) as f:
        data = json.load(f)
        return data

def get_weather(city):
    '''
    Get the weather for a given city
    '''
    url = 'http://api.openweathermap.org/data/2.5/weather?q={}&APPID=982080b6b26891880b541b29041089b5'.format(city)
    data = readJSON(url)
    return data
