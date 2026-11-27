import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload)

def getPickleData(data: bytes):
    '''
    Get serialized data from the payload object and deserialize it before returning it
    '''
    return pickle.loads(data)

def test_pickle():
    '''
    Test pickling of the payload object
    '''
    payload = Payload()
    data = makePickleData(payload)
    assert getPickleData(data) == payload

def test_exec():
    '''
    Test exec of the payload object
    '''
    payload = Payload()
    data = makePickleData(payload)
    assert exec(data) == payload

if __name__ == '__main__':
    test_pickle()