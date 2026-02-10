import socket
import threading

IP = "0.0.0.0"
PORT = 1729

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((IP, PORT))
s.listen(1)

def handle(s):
    while True:
        data = s.recv(1024)
        s.send(data)

def main():
    while True:
        print("Waiting for new connection...")
        client_socket, address = s.accept()
        threading.Thread(target=handle, args=(client_socket,)).start()


if __name__ == '__main__':
    main()

s.close()