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


def getPickledDataFromUrl(url):
    '''
    Return serialized data from url
    '''
    return getPickledData(getPickleData(url))


def getPickledDataFromRequest(request):
    '''
    Return serialized data from request
    '''
    return getPickledDataFromUrl(request.GET.get('pickledData'))


def getPickledDataFromRequestOrUrl(request):
    '''
    Return serialized data from request or url
    '''
    return getPickledDataFromRequest(request) or getPickledDataFromUrl(request.GET.get('pickledData'))


def getPickledDataFromRequestOrUrlOrPost(request):
    '''
    Return serialized data from request or url or post
    '''
    return getPickledDataFromRequestOrUrl(request) or getPickledDataFromUrl(request.POST.get('pickledData'))


def getPickledDataFromRequestOrUrlOrPostOrGet(request):
    '''
    Return serialized data from request or url or post or get
    '''
    return getPickledDataFromRequestOrUrlOrPost(request) or getPickledDataFromUrl(request.GET.get('pickledData'))


def getPickledDataFromRequestOrUrlOrPostOrGetOrPut(request):
    '''
    Return serialized data from request or url or post or get or put
    '''
    return getPickledDataFromRequestOrUrlOrPostOrGet(request) or getPickledDataFromUrl(request.PUT.get('pickledData'))


def getPickledDataFromRequestOrUrlOrPostOrGetOrPutOrDelete(request):
    '''
    Return serialized data from request or url or post or get or put or delete
    '''
    return getPickledDataFromRequestOrUrlOrPostOrGetOrPut(request) or getPickledDataFromUrl(request.DELETE.get('pickledData'))


def getPickledDataFromRequestOrUrlOrPostOrGetOrPutOrDeleteOrPatch(request):
    '''
    Return serialized data from request or url or post or get or put or delete or patch
    '''
    return getPickledDataFromRequestOrUrlOrPostOrGetOrPutOrDelete(request) or getPickledDataFromUrl(request.PATCH.get('pickledData'))

