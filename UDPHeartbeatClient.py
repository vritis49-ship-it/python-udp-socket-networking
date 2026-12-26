# UDPHeartbeatClient.py

import time
import random
from socket import *

serverName = '127.0.0.1'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)

print(f'Sending Heartbeats to {serverName}...')

# Send heartbeats forever
sequence_number = 0

try:
    while True:
        sequence_number += 1
        current_time = time.time()
        message = f'Heartbeat {sequence_number} {current_time}'
        
        # --- Simulating Packet Loss ---
        # We roll a dice. If it's 1, we SKIP sending (fake a lost packet)
        # This proves your Server works correctly!
        if random.randint(1, 10) < 3: # 20% chance to skip
            print(f'Simulating packet loss for Seq {sequence_number}...')
            time.sleep(1.0)
            continue
            
        # Send the Heartbeat
        clientSocket.sendto(message.encode(), (serverName, serverPort))
        print(f'Sent Heartbeat {sequence_number}')
        
        # Wait 1 second before next beat
        time.sleep(1.0)

except KeyboardInterrupt:
    print("\nStopping Heartbeat Client...")
    clientSocket.close()
