import json
import urllib.request as request
def readJSON(url):
    '''
    Read a json file from a url
    and return the parsed json object
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data)

def get_data(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return data

def get_data_json(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return json.loads(data)

def get_data_csv(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return data.decode('utf-8')

def get_data_csv_pandas(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return pd.read_csv(io.StringIO(data.decode('utf-8')))

def get_data_csv_pandas_url(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return pd.read_csv(io.StringIO(data.decode('utf-8')))

def get_data_csv_pandas_url_no_header(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return pd.read_csv(io.StringIO(data.decode('utf-8')), header=None)

def get_data_csv_pandas_url_no_header_no_index(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()
    return pd.read_csv(io.StringIO(data.decode('utf-8')), header=None, index_col=False)

def get_data_csv_pandas_url_no_header_no_index_no_names(url):
    '''
    Get the data from a url
    '''
    response = request.urlopen(url)
    data = response.read()