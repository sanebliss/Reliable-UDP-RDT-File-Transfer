import socket
import time

# Create UDP socket and bind to localhost
server_ip = "127.0.0.1"
port = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((server_ip, port))

print("Server is running...")

filename = "sample.pdf"

# Read PDF file in binary
with open(filename, "rb") as f:
    data = f.read()

while True:
    msg, client_addr = sock.recvfrom(1024)

    if msg.decode() == "REQUEST":
        print("Client requested file")

        # Calculate total chunks
        total_chunks = len(data) // 1024 + 1
        sock.sendto(str(total_chunks).encode(), client_addr)

        # Send chunks with sequence number
        for i in range(total_chunks):
            chunk = data[i*1024:(i+1)*1024]
            packet = str(i).encode() + b"|" + chunk
            sock.sendto(packet, client_addr)
            time.sleep(0.001)

        print("File sent successfully")