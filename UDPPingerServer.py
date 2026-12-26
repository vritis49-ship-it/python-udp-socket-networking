# UDPPingerServer.py
import random
from socket import *

#servername
serverName = '127.0.0.1'
# Create a UDP socket
# We bind to '' to listen on all interfaces
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind((serverName, 12000))

print('The server is running on ' +serverName)

while True:
    # Generate random number in the range of 0 to 10
    rand = random.randint(0, 10)
    
    # Receive the client packet
    message, address = serverSocket.recvfrom(1024)
    
    # Capitalize the message from the client
    message = message.upper()
    
    # If rand is less than 4, we consider the packet lost and do not respond
    if rand < 4:
        # We print this so YOU know it happened, but the client will see a timeout
        print('Packet Lost - Ignored Client Request')
        continue
        
    # Otherwise, the server responds
    serverSocket.sendto(message, address)