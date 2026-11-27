from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    return pickle.loads(pickled)


def getPickledData(data):
    '''
    Return serialized data
    '''
    return pickle.dumps(data)


def getPickledDataFromRequest(request):
    '''
    Return serialized data from request
    '''
    return getPickledData(request.POST.get('data'))


def getPickledDataFromSession(request):
    '''
    Return serialized data from session
    '''
    return getPickledData(request.session.get('data'))


def setPickledDataToSession(request, data):
    '''
    Set serialized data to session
    '''
    request.session['data'] = getPickledData(data)


def setPickledDataToRequest(request, data):
    '''
    Set serialized data to request
    '''
    request.POST['data'] = getPickledData(data)


def getPickledDataFromSessionOrRequest(request):
    '''
    Return serialized data from session or request
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request)


def getPickledDataFromSessionOrRequestOrDefault(request, default):
    '''
    Return serialized data from session or request or default
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request) or default


def getPickledDataFromSessionOrRequestOrNone(request):
    '''
    Return serialized data from session or request or None
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request) or None


def getPickledDataFromSessionOrRequestOrEmpty(request):
    '''
    Return serialized data from session or request or empty
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request) or ''


def getPickledDataFromSessionOrRequestOrEmptyDict(request):
    '''
    Return serialized data from session or request or empty dict
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request) or {}


def getPickledDataFromSessionOrRequestOrEmptyList(request):
    '''
    Return serialized data from session or request or empty list
    '''
    return getPickledDataFromSession(request) or getPickledDataFromRequest(request) or []


def getPickledDataFromSessionOrRequestOrEmptyTuple(request):
    '''
    Return serialized data from session or request or empty tuple
    '''