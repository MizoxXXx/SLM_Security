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
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
    return render(request, 'home/home.html', {'data': data})


def get_data_by_id(request, id):
    '''
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
    return render(request, 'home/home.html', {'data': data[id]})


def get_data_by_id_and_type(request, id, type):
    '''
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
    return render(request, 'home/home.html', {'data': data[id][type]})


def get_data_by_id_and_type_and_subtype(request, id, type, subtype):
    '''
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
    return render(request, 'home/home.html', {'data': data[id][type][subtype]})


def get_data_by_id_and_type_and_subtype_and_subsubtype(request, id, type, subtype, subsubtype):
    '''
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
    return render(request, 'home/home.html', {'data': data[id][type][subtype][subsubtype]})


def get_data_by_id_and_type_and_subtype_and_subsubtype_and_subsubsubtype(request, id, type, subtype, subsubtype, subsubsubtype):
    '''
    Return data for the home page
    '''
    data = getPickleData('data/data.pickle')
   