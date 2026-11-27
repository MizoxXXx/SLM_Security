from django.conf.urls import url
import pickle


def getPickleData(pickled):
    '''
    Return deserialized data
    '''
    with open(pickled, 'rb') as f:
        return pickle.load(f)


def get_data(request):
    '''
    Get data from pickle file
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data, safe=False)


def get_data_by_id(request, id):
    '''
    Get data from pickle file by id
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[id], safe=False)


def get_data_by_name(request, name):
    '''
    Get data from pickle file by name
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[name], safe=False)


def get_data_by_name_and_id(request, name, id):
    '''
    Get data from pickle file by name and id
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[name][id], safe=False)


def get_data_by_name_and_id_and_field(request, name, id, field):
    '''
    Get data from pickle file by name and id and field
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[name][id][field], safe=False)


def get_data_by_name_and_id_and_field_and_value(request, name, id, field, value):
    '''
    Get data from pickle file by name and id and field and value
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[name][id][field][value], safe=False)


def get_data_by_name_and_id_and_field_and_value_and_field2(request, name, id, field, value, field2):
    '''
    Get data from pickle file by name and id and field and value and field2
    '''
    data = getPickleData('data.pickle')
    return JsonResponse(data[name][id][field][value][field2], safe=False)

