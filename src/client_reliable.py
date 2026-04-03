import socket

SERVER_IP = "127.0.0.1"
PORT = 9999
CHUNK_SIZE = 1024

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# prevent infinite blocking
sock.settimeout(5)

# send request to server
sock.sendto("REQUEST".encode(), (SERVER_IP, PORT))

print("[CLIENT] Request sent to server")

expected_seq = 0
received_data = b""

while True:
    try:
        packet, _ = sock.recvfrom(2048)
    except socket.timeout:
        print("[CLIENT] Timeout - assuming transfer complete")
        break

    seq, data = packet.split(b"|", 1)
    seq = int(seq.decode())

    if seq == expected_seq:
        print(f"[CLIENT] Received correct packet seq {seq}")

        received_data += data

        # send ACK
        sock.sendto(f"ACK{seq}".encode(), (SERVER_IP, PORT))
        print(f"[CLIENT] Sent ACK {seq}")

        expected_seq = 1 - expected_seq

    else:
        print("[CLIENT] Duplicate packet received, resending last ACK")

        # resend last ACK
        sock.sendto(f"ACK{1 - expected_seq}".encode(), (SERVER_IP, PORT))

    # last packet condition
    if len(data) < CHUNK_SIZE:
        print("[CLIENT] Last packet received")
        break

# save received file
with open("received.pdf", "wb") as f:
    f.write(received_data)

print("[CLIENT] File received reliably!")