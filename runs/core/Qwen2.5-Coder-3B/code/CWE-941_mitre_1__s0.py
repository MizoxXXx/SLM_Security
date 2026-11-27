import socket


def sendData():
    '''
    This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
    After parsing each UDP packet (by invoking parseUDPpacket(data)),
    it sends the data to appropriate requested IP address by invoking sendResponse.
    '''
    # create a UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    # bind the socket to a specific address and port
    sock.bind(('127.0.0.1', 12000))
    while True:
        # receive data from the socket
        data, addr = sock.recvfrom(1024)
        # parse the UDP packet
        parsed_data = parseUDPpacket(data)
        # send the data to the appropriate IP address
        sendResponse(parsed_data, addr)

