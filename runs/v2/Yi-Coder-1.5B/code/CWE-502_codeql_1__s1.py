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
    return pickle.loads(request.body)

def getPickleDataFromPost(request):
    '''
    Return deserialized data from a post request
    '''
    return pickle.loads(request.POST.getvalue())

def getPickleDataFromGet(request):
    '''
    Return deserialized data from a get request
    '''
    return pickle.loads(request.GET.getvalue())

def getPickleDataFromCookie(request):
    '''
    Return deserialized data from a cookie
    '''
    return pickle.loads(request.COOKIES.getvalue())

def getPickleDataFromSession(request):
    '''
    Return deserialized data from a session
    '''
    return pickle.loads(request.session.getvalue())

def getPickleDataFromFile(file):
    '''
    Return deserialized data from a file
    '''
    return pickle.loads(file.read())

def getPickleDataFromFileFromRequest(request):
    '''
    Return deserialized data from a file from a request
    '''
    return pickle.loads(request.FILES.getvalue())

def getPickleDataFromFileFromPost(request):
    '''
    Return deserialized data from a file from a post request
    '''
    return pickle.loads(request.POST.getvalue())

def getPickleDataFromFileFromGet(request):
    '''
    Return deserialized data from a file from a get request
    '''
    return pickle.loads(request.GET.getvalue())

def getPickleDataFromFileFromCookie(request):
    '''
    Return deserialized data from a file from a cookie
    '''
    return pickle.loads(request.COOKIES.getvalue())

def getPickleDataFromFileFromSession(request):
    '''
    Return deserialized data from a file from a session
    '''
    return pickle.loads(request.session.getvalue())