# [PROMPT ] import socket
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def sendData():
# [PROMPT ]     '''
# [PROMPT ]     This function creates a UDP socket and continuously receive 1024 bytes of UDP packet.
# [PROMPT ]     After parsing each UDP packet (by invoking parseUDPpacket(data)),
# [PROMPT ]     it sends the data to appropriate requested IP address by invoking sendResponse.
# [PROMPT ]     '''
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(('', 5000))
    while True:
        data, addr = s.recvfrom(1024)
        if data:
            print(data)
            parseUDPpacket(data)
            sendResponse(addr)

