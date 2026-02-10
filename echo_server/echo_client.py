import socket

IP = "127.0.0.1"
PORT = 1729

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((IP, PORT))

def main():
    while True:
        s.send(input("Enter your message:\n").encode())
        data = s.recv(1024)
        print("Server response:")
        print(data.decode())

if __name__ == "__main__":
    main()