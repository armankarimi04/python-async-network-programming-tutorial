# Very basic example of using the socket module

import socket

# Create a socket object
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to a remote host
s.connect(address=('www.example.com', 80))

# Send data
s.send(b'GET / HTTP/1.1\r\n\r\n')

# Receive data
data = s.recv(1024)
print(data)

# Close the socket
s.close()