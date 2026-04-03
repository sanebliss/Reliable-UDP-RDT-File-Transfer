import socket

# Create UDP socket
server_ip = "127.0.0.1"
port = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Send request to server
sock.sendto("REQUEST".encode(), (server_ip, port))

# Receive total chunks
total_chunks, _ = sock.recvfrom(1024)
total_chunks = int(total_chunks.decode())

chunks = {}

# Receive all packets
while len(chunks) < total_chunks:
    packet, _ = sock.recvfrom(2048)

    seq, data = packet.split(b"|", 1)
    seq = int(seq.decode())

    chunks[seq] = data

# Reassemble file in correct order
received_data = b""
for i in range(total_chunks):
    received_data += chunks[i]

# Save file
with open("received.pdf", "wb") as f:
    f.write(received_data)

print("File received successfully")