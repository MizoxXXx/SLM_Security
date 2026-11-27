import socket


def sendData():
    '''
    This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
    After parsing each UDP packet (by invoking parseUDPpacket(data)),
    it sends the data to appropriate requested IP address by invoking sendResponse.
    '''
    udpSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udpSocket.bind(('', 12345))

    while True:
        data, addr = udpSocket.recvfrom(1024)
        print('Received from %s:%s' % addr)
        print(data)
        parseUDPpacket(data)
        sendResponse(addr)

def parseUDPpacket(data):
    '''
    This function parses the UDP packet and prints the data.
    '''
    print(data)

def sendResponse(addr):
    '''
    This function sends the response to the UDP packet.
    '''
    response = 'Hello, I am server.'