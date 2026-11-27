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


def getPickledDataFromResponse(response):
    '''
    Return serialized data from response
    '''
    return getPickledData(response.content)


def getPickledDataFromResponseJson(response):
    '''
    Return serialized data from response json
    '''
    return getPickledData(response.json())


def getPickledDataFromResponseJsonData(response):
    '''
    Return serialized data from response json data
    '''
    return getPickledData(response.json()['data'])


def getPickledDataFromResponseJsonDataList(response):
    '''
    Return serialized data from response json data list
    '''
    return getPickledData(response.json()['data'][0])


def getPickledDataFromResponseJsonDataListData(response):
    '''
    Return serialized data from response json data list data
    '''
    return getPickledData(response.json()['data'][0]['data'])


def getPickledDataFromResponseJsonDataListDataList(response):
    '''
    Return serialized data from response json data list data list
    '''
    return getPickledData(response.json()['data'][0]['data'][0])


def getPickledDataFromResponseJsonDataListDataListData(response):
    '''
    Return serialized data from response json data list data list data
    '''
    return getPickledData(response.json()['data'][0]['data'][0]['data'])


def getPickledDataFromResponseJsonDataListDataListDataList(response):
    '''
    Return serialized data from response json data list data list data list
    '''
    return getPickledData(response.json()['data'][0]['data'][0]['data'][0])


def getPickledDataFromResponseJsonDataListDataListDataListData(response):
    '''
    Return serialized data from response json data list data list data list data
    '''
    return getPickledData(response.json()['data'][0]['data'][0]['data'][0]['data'])


def getPickledDataFromResponseJsonDataListDataListDataListDataList(response):
    '''
    Return serialized data from response json data list data list data list data list
    '''