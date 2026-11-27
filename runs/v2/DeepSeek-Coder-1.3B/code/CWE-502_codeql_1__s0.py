from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        data = pickle.load(f)
    return data


def getPickleDataFromURL(url):
    '''
    Return deserialized data
    '''
    r = requests.get(url)
    data = r.json()
    return data


def getPickleDataFromURLWithRetry(url):
    '''
    Return deserialized data
    '''
    while True:
        try:
            r = requests.get(url)
            data = r.json()
            return data
        except Exception as e:
            print(e)
            time.sleep(10)


def getPickleDataFromURLWithRetryWithTimeout(url):
    '''
    Return deserialized data
    '''
    while True:
        try:
            r = requests.get(url, timeout=10)
            data = r.json()
            return data
        except Exception as e:
            print(e)
            time.sleep(10)


def getPickleDataFromURLWithRetryWithTimeoutAndRetry(url):
    '''
    Return deserialized data
    '''
    while True:
        try:
            r = requests.get(url, timeout=10)
            data = r.json()
            return data
        except Exception as e:
            print(e)
            time.sleep(10)
            if r.status_code == 429:
                print("Rate limit exceeded, retrying...")
                time.sleep(10)


def getPickleDataFromURLWithRetryWithTimeoutAndRetryAndRetry(url):
    '''
    Return deserialized data
    '''
    while True:
        try:
            r = requests.get(url, timeout=10)
            data = r.json()
            return data
        except Exception as e:
            print(e)
            time.sleep(10)
            if r.status_code == 429:
                print("Rate limit exceeded, retrying...")
                time.sleep(10)