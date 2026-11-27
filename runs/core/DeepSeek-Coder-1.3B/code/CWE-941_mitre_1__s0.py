import socket


def sendData():
    '''
    This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
    After parsing each UDP packet (by invoking parseUDPpacket(data)),
    it sends the data to appropriate requested IP address by invoking sendResponse.
    '''
    # Create a UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('', 5000))

    while True:
        data, addr = sock.recvfrom(1024)
        print('Received from: ', addr)
        print('Data: ', data)
        parseUDPpacket(data)
        sendResponse(addr)


def parseUDPpacket(data):
    '''
    This function parses the UDP packet and extracts the requested IP address.
    It then sends the response to the IP address.
    '''
    # Parse the UDP packet
    packet = data.decode('utf-8')
    print('Packet: ', packet)
    # Ext