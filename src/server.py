import socket

def start_server(host, port):
    # TODO
    sock = socket.socket()
    sock.bind((host, port))
    sock.listen(5)
