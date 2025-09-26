"""
main.py
Orquesta la aplicación LinkChat, integrando la capa de enlace y la interfaz gráfica.
"""

from frame import Frame
from link_layer import LinkLayer
from chat_window import ChatWindow
from PyQt6.QtWidgets import QApplication
import sys
import threading
from config import LOCAL_IP, LOCAL_PORT, DEST_IP, DEST_PORT, USUARIO

link_layer = LinkLayer(LOCAL_IP, LOCAL_PORT)

# Función para enviar mensajes
def enviar_mensaje(mensaje):
    frame = Frame(USUARIO, "Usuario2", mensaje)
    link_layer.send_frame(frame, DEST_IP, DEST_PORT)

# Hilo para recibir mensajes
def recibir_mensajes(chat_window):
    while True:
        frame, addr = link_layer.receive_frame()
        if frame.dst == USUARIO:
            chat_window.display_message(frame.src, frame.data)

# Inicializa la aplicación PyQt6
app = QApplication(sys.argv)
chat_window = ChatWindow(enviar_mensaje)
chat_window.show()

# Inicia el hilo de recepción de mensajes
thread = threading.Thread(target=recibir_mensajes, args=(chat_window,), daemon=True)
thread.start()

# Ejecuta la aplicación
sys.exit(app.exec())
