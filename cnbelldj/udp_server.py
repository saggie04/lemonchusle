import socket

def caesar_cipher(text, shift=3):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def main():
    IP = "0.0.0.0"
    PORT = 8080
    BUFFER_SIZE = 1024

    # Create UDP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((IP, PORT))
    print(f"UDP server running on port {PORT}...")

    while True:
        data, addr = server_socket.recvfrom(BUFFER_SIZE)
        word = data.decode()
        print(f"Received from {addr}: {word}")

        cipher_text = caesar_cipher(word)
        server_socket.sendto(cipher_text.encode(), addr)
        print(f"Sent to {addr}: {cipher_text}")

if __name__ == "__main__":
    main()

