"""
link_layer.py
Implementa el envío y recepción de tramas usando sockets UDP.
"""

import socket
from frame import Frame

class LinkLayer:
    def __init__(self, local_ip, local_port):
        """
        Inicializa la capa de enlace con IP y puerto local.
        """
        self.local_ip = local_ip
        self.local_port = local_port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((self.local_ip, self.local_port))

    def send_frame(self, frame, dest_ip, dest_port):
        """
        Envía una trama a la dirección y puerto destino.
        """
        self.sock.sendto(frame.to_bytes(), (dest_ip, dest_port))

    def receive_frame(self):
        """
        Recibe una trama y devuelve el objeto Frame y la dirección del remitente.
        """
        data, addr = self.sock.recvfrom(1024)
        frame = Frame.from_bytes(data)
        return frame, addr

    def close(self):
        """
        Cierra el socket.
        """
        self.sock.close()
