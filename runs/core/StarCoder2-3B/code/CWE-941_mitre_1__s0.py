import socket


def sendData():
    '''
    This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
    After parsing each UDP packet (by invoking parseUDPpacket(data)),
    it sends the data to appropriate requested IP address by invoking sendResponse.
    '''
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(('', 5000))
    while True:
        data, addr = s.recvfrom(1024)
        if data:
            print(data)
            parseUDPpacket(data)
            sendResponse(addr)


def parseUDPpacket(data):
    '''
    This function parses the UDP packet received from the client.
    It extracts the IP address of the client and the port number of the client.
    It also extracts the type of the request from the packet.
    '''
    ip = data[1:].split(' ')[0]
    port = data[1:].split(' ')[1]
    type = data[1:].split(' ')[2]
    return ip, port, type

