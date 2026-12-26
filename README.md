# Python UDP Socket Networking

A collection of Python network programming implementations built with the standard `socket` library to demonstrate User Datagram Protocol (UDP) client-server communication, latency measurement, and connection health monitoring.

## Key Features
- **Basic UDP Client & Server (`UDPClient.py`, `UDPServer.py`):** Sends and receives datagrams over UDP with basic request-response handling.
- **UDP Pinger (`UDPPingerClient.py`, `UDPPingerServer.py`):** Measures Round-Trip Time (RTT) and handles packet loss using socket timeouts.
- **UDP Heartbeat Monitor (`UDPHeartbeatClient.py`, `UDPHeartbeatServer.py`):** Tracks continuous client availability and detects lost packets or client timeouts on the server side.

## Tech Stack & Concepts
- **Language:** Python 3
- **Networking:** UDP Sockets, Client-Server Architecture, Timeout & Packet Loss Handling, RTT Calculation

## Project Structure
- `UDPClient.py` / `UDPServer.py` – Core UDP datagram exchange
- `UDPPingerClient.py` / `UDPPingerServer.py` – Ping utility with RTT and packet loss simulation
- `UDPHeartbeatClient.py` / `UDPHeartbeatServer.py` – Heartbeat monitoring for connection status

## How to Run
1. Clone this repository.
2. Open two terminal windows.
3. Start a server script in the first terminal (e.g., `python UDPServer.py` or `python UDPPingerServer.py`).
4. Run the matching client script in the second terminal (e.g., `python UDPClient.py` or `python UDPPingerClient.py`).
