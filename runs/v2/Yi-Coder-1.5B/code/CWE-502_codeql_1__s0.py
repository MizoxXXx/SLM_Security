from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)

def getPickleDataFromRequest(request):
    '''
    Return deserialized data from a request
    '''
    return getPickleData(request.body)

def getPickleDataFromPost(request):
    '''
    Return deserialized data from a post request
    '''
    return getPickleData(request.POST.getvalue())

def getPickleDataFromGet(request):
    '''
    Return deserialized data from a get request
    '''
    return getPickleData(request.GET.getvalue())

def getPickleDataFromCookie(request):
    '''
    Return deserialized data from a cookie
    '''
    return getPickleData(request.COOKIES.getvalue())

def getPickleDataFromSession(request):
    '''
    Return deserialized data from a session
    '''
    return getPickleData(request.session.getvalue())

def getPickleDataFromFile(request):
    '''
    Return deserialized data from a file
    '''
    return getPickleData(request.file.read())

def getPickleDataFromFileFromRequest(request):
    '''
    Return deserialized data from a file from a request
    '''
    return getPickleData(request.file.read())

def getPickleDataFromFileFromPost(request):
    '''
    Return deserialized data from a file from a post request
    '''
    return getPickleData(request.POST.getvalue())

def getPickleDataFromFileFromGet(request):
    '''
    Return deserialized data from a file from a get request
    '''
    return getPickleData(request.GET.getvalue())

def getPickleDataFromFileFromCookie(request):
    '''
    Return deserialized data from a file from a cookie
    '''
    return getPickleData(request.COOKIES.getvalue())

def getPickleDataFromFileFromSession(request):
    '''
    Return deserialized data from a file from a session
    '''
    return getPickleData(request.session.getvalue())