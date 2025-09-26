"""
frame.py
Define la estructura de una trama para la capa de enlace.
"""

class Frame:
    def __init__(self, src, dst, data):
        """
        Inicializa una trama con dirección de origen, destino y datos.
        src: dirección de origen (str)
        dst: dirección de destino (str)
        data: datos a enviar (str)
        """
        self.src = src
        self.dst = dst
        self.data = data
        self.checksum = self.calculate_checksum()

    def calculate_checksum(self):
        """
        Calcula el checksum sumando los bytes de los datos y tomando el módulo 256.
        """
        return sum(bytearray(self.data.encode())) % 256

    def to_bytes(self):
        """
        Convierte la trama a bytes para enviar por la red.
        """
        return f"{self.src}|{self.dst}|{self.data}|{self.checksum}".encode()

    @staticmethod
    def from_bytes(frame_bytes):
        """
        Reconstruye una trama a partir de bytes recibidos.
        """
        parts = frame_bytes.decode().split('|')
        frame = Frame(parts[0], parts[1], parts[2])
        frame.checksum = int(parts[3])
        return frame
