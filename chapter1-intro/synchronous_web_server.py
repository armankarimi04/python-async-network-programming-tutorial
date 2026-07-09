# Example of traditional synchronous web server

import socket

def process_data(data):
    return "OK"

def handle_client(client_socket):
    # Handle client request
    data = client_socket.recv(1024)
    
    # Process data
    response = process_data(data)
    client_socket.sendall(response)
    client_socket.close()
    
    
def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind('locahost', 8000)
    server_socket.listen(5)
    while True:
        client_socket, addr = server_socket.accept()
        handle_client(client_socket)
        
        
if __name__ == "__main__":
    main()
    
# Each client connection requires a separate thread or process,
# leading to resource inefficiency and scalability issues as the number of concurrent connections grows.