import socket
import time
import random

SERVER_IP = "127.0.0.1"
PORT = 9999
CHUNK_SIZE = 1024
LOSS_PROBABILITY = 0.3   # simulate packet loss (30%)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((SERVER_IP, PORT))

# timeout for ACK waiting
sock.settimeout(2)

print("[SERVER] RDT Server running...")

filename = "sample.pdf"

with open(filename, "rb") as f:
    data = f.read()

while True:
    try:
        msg, addr = sock.recvfrom(1024)
    except socket.timeout:
        continue

    if msg.decode() == "REQUEST":
        print("[SERVER] Client requested file")

        seq = 0

        # Stop-and-Wait Protocol
        for i in range(0, len(data), CHUNK_SIZE):
            chunk = data[i:i + CHUNK_SIZE]
            packet = str(seq).encode() + b"|" + chunk

            while True:
                # Simulate packet loss
                if random.random() < LOSS_PROBABILITY:
                    print(f"[SERVER] Simulating packet loss for seq {seq}")
                else:
                    sock.sendto(packet, addr)
                    print(f"[SERVER] Sent packet seq {seq}")

                try:
                    ack, _ = sock.recvfrom(1024)

                    if ack.decode() == f"ACK{seq}":
                        print(f"[SERVER] ACK {seq} received")
                        seq = 1 - seq   # alternate sequence number
                        break

                except socket.timeout:
                    print(f"[SERVER] Timeout! Resending seq {seq}")

        print("[SERVER] File transfer completed")