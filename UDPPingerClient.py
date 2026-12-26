# UDPPingerClient.py

import time
from socket import *

# Server details
serverName = '127.0.0.1'
serverPort = 12000

# Create socket and set timeout to 1 second
clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(1)

# Variables to track statistics
rtt_list = []
packets_lost = 0

print(f'Pinging {serverName}:')

# Send 10 pings
for sequence_number in range(1, 11):
    send_time = time.time()
    # Message format: Ping sequence_number time
    message = f'Ping {sequence_number} {send_time}'
    
    try:
        # Send message
        clientSocket.sendto(message.encode(), (serverName, serverPort))
        
        # Wait for reply
        modifiedMessage, serverAddress = clientSocket.recvfrom(1024)
        
        # Calculate RTT
        receive_time = time.time()
        rtt = receive_time - send_time
        rtt_list.append(rtt)
        
        print(f'Reply from {serverName}: seq={sequence_number} time={rtt:.6f}s')
        
    except timeout:
        packets_lost += 1
        print('Request timed out')

print('\n--- Ping statistics ---')
print(f'10 packets transmitted, {10 - packets_lost} received, {packets_lost*10.0}% packet loss')

if rtt_list:
    min_rtt = min(rtt_list)
    max_rtt = max(rtt_list)
    avg_rtt = sum(rtt_list) / len(rtt_list)
    print(f'RTT min/avg/max = {min_rtt:.6f}/{avg_rtt:.6f}/{max_rtt:.6f} seconds')
else:
    print('No packets received.')

clientSocket.close()
