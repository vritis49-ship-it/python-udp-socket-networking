# UDPHeartbeatServer.py

import time
from socket import *

# Create a UDP socket
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', 12000))

# Set a timeout of 4 seconds.
# If we don't hear from the client for 4 seconds, we assume it crashed.
serverSocket.settimeout(4.0)

print('Heartbeat Server is listening on port 12000...')

last_sequence = 0
first_packet_received = False

while True:
    try:
        # Wait for a packet
        message, address = serverSocket.recvfrom(1024)
        
        # Decode the message
        # Format: "Heartbeat sequence_number timestamp"
        data = message.decode().split()
        
        if data[0] == "Heartbeat":
            seq_number = int(data[1])
            client_time = float(data[2])
            current_time = time.time()
            
            # --- HD Requirement 1: Report Packet Loss ---
            if first_packet_received:
                # If we jump from seq 1 to seq 3, we missed packet 2.
                packets_missed = seq_number - last_sequence - 1
                if packets_missed > 0:
                    print(f'[WARNING] Packet Loss Detected: {packets_missed} packet(s) missing!')
            
            # --- HD Requirement 2: Measure Latency ---
            # Calculate time difference between client send time and server receive time
            time_diff = current_time - client_time
            print(f'Heartbeat {seq_number} received. Time difference: {time_diff:.6f}s')
            
            # Update state for next loop
            last_sequence = seq_number
            first_packet_received = True
            
    except timeout:
        # --- HD Requirement 3: Detect Application Failure ---
        # This block runs only if the client goes silent for > 4 seconds
        if first_packet_received:
            print('[ALERT] Client application has stopped (No heartbeat received)')
            # Reset state to wait for a new session
            first_packet_received = False
            last_sequence = 0