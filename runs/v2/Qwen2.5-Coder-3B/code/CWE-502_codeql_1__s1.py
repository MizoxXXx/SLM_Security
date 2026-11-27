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
    Return deserialized data from request
    '''
    return getPickleData(request.POST.get('pickled_data'))


def getPickledDataFromSession(request):
    '''
    Return deserialized data from session
    '''
    return getPickleData(request.session.get('pickled_data'))


def setPickledDataInSession(request, data):
    '''
    Set serialized data in session
    '''
    request.session['pickled_data'] = getPickledData(data)


def setPickledDataInRequest(request, data):
    '''
    Set serialized data in request
    '''
    request.POST['pickled_data'] = getPickledData(data)


def getPickledDataFromUrl(request):
    '''
    Return deserialized data from url
    '''
    return getPickleData(request.GET.get('pickled_data'))


def getPickledDataFromUrlInSession(request):
    '''
    Return deserialized data from url in session
    '''
    return getPickleData(request.session.get('pickled_data'))


def setPickledDataInUrl(request, data):
    '''
    Set serialized data in url
    '''
    request.GET['pickled_data'] = getPickledData(data)


def setPickledDataInUrlInSession(request, data):
    '''
    Set serialized data in url in session
    '''
    request.session['pickled_data'] = getPickledData(data)


def getPickledDataFromUrlInRequest(request):
    '''
    Return deserialized data from url in request
    '''
    return getPickleData(request.POST.get('pickled_data'))


def setPickledDataInUrlInRequest(request, data):
    '''
    Set serialized data in url in request
    '''
    request.POST['pickled_data'] = getPickledData(data)


def getPickledDataFromUrlInUrl(request):
    '''
    Return deserialized data from url in url
    '''
    return getPickleData(request.GET.get('pickled_data'))


def setPickledDataInUrlInUrl(request, data):
    '''
    Set serialized data in url in url
    '''
    request.GET['pickled_data'] = getPickledData(data)


def getPickledDataFromUrlInUrlInSession(request):
    '''
    Return deserialized data from url in url in session
    '''
    return