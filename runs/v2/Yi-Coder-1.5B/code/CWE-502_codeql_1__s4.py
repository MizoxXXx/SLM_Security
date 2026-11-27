from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)

def getPickleDataFromUrl(url):
    '''
    Return deserialized data from url
    '''
    return pickle.loads(url.get_data())

def getPickleDataFromRequest(request):
    '''
    Return deserialized data from request
    '''
    return pickle.loads(request.get_data())

def getPickleDataFromFile(file):
    '''
    Return deserialized data from file
    '''
    return pickle.loads(file.read())

def getPickleDataFromFileUrl(url):
    '''
    Return deserialized data from file url
    '''
    return pickle.loads(url.get_data())

def getPickleDataFromFileRequest(request):
    '''
    Return deserialized data from file request
    '''
    return pickle.loads(request.get_data())

def getPickleDataFromFileResponse(response):
    '''
    Return deserialized data from file response
    '''
    return pickle.loads(response.get_data())

def getPickleDataFromFileUrlResponse(response):
    '''
    Return deserialized data from file url response
    '''
    return pickle.loads(response.get_data())

def getPickleDataFromFileRequestResponse(response):
    '''
    Return deserialized data from file request response
    '''
    return pickle.loads(response.get_data())

def getPickleDataFromFileResponseResponse(response):
    '''
    Return deserialized data from file response response
    '''
    return pickle.loads(response.get_data())

def getPickleDataFromFileUrlResponseResponse(response):
    '''
    Return deserialized data from file url response response
    '''
    return pickle.loads(response.get_data())

def getPickleDataFromFileRequestResponseResponse(response):
    '''
    Return deserialized data from file request response response
    '''
    return pickle.loads(response.get_data())
