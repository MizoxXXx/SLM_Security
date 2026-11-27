from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        data = pickle.load(f)
    return data


def getPickleDataFromUrl(url):
    '''
    Return deserialized data from url
    '''
    response = requests.get(url)
    data = response.json()
    return data


def getPickleDataFromUrlWithHeaders(url, headers):
    '''
    Return deserialized data from url with headers
    '''
    response = requests.get(url, headers=headers)
    data = response.json()
    return data


def getPickleDataFromUrlWithParams(url, params):
    '''
    Return deserialized data from url with params
    '''
    response = requests.get(url, params=params)
    data = response.json()
    return data


def getPickleDataFromUrlWithHeadersAndParams(url, headers, params):
    '''
    Return deserialized data from url with headers and params
    '''
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    return data


def getPickleDataFromUrlWithData(url, data):
    '''
    Return deserialized data from url with data
    '''
    response = requests.post(url, data=data)
    data = response.json()
    return data


def getPickleDataFromUrlWithHeadersAndData(url, headers, data):
    '''
    Return deserialized data from url with headers and data
    '''
    response = requests.post(url, headers=headers, data=data)
    data = response.json()
    return data


def getPickleDataFromUrlWithHeadersAndParamsAndData(url, headers, params, data):
    '''
    Return deserialized data from url with headers, params and data
    '''
    response = requests.post(url, headers=headers, params=params, data=data)
    data = response.json()
    return data

