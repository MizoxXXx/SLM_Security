import socket


def sendData():
    '''
    This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
    After parsing each UDP packet (by invoking parseUDPpacket(data)),
    it sends the data to appropriate requested IP address by invoking sendResponse.
    '''
    # Create a UDP socket
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Bind the socket to a specific IP address and port
    s.bind(('127.0.0.1', 12345))

    # Receive data from the client
    while True:
        data, addr = s.recvfrom(1024)
        print("Received data from client:", data.decode())

        # Parse the UDP packet
        parsed_data = parseUDPpacket(data)

        # Send the parsed data to the appropriate IP address
        sendResponse(parsed_data, addr)

