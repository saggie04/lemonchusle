import socket

def main():
    SERVER_IP = "127.0.0.1"  # Change to server IP if needed
    SERVER_PORT = 8080
    BUFFER_SIZE = 1024

    # Create UDP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    message = input("Enter a word to encrypt: ")
    client_socket.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

    data, _ = client_socket.recvfrom(BUFFER_SIZE)
    cipher_text = data.decode()
    print(f"Cipher text from server: {cipher_text}")

    client_socket.close()

if __name__ == "__main__":
    main()

