"""
chat_window.py
Interfaz gráfica de chat usando PyQt6.
"""

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton
from PyQt6.QtCore import QThread, pyqtSignal

class ChatWindow(QWidget):
    def __init__(self, send_callback):
        """
        Inicializa la ventana de chat.
        send_callback: función para enviar mensajes.
        """
        super().__init__()
        self.setWindowTitle("LinkChat")
        self.layout = QVBoxLayout()
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        self.input = QLineEdit()
        self.send_button = QPushButton("Enviar")
        self.layout.addWidget(self.chat_area)
        self.layout.addWidget(self.input)
        self.layout.addWidget(self.send_button)
        self.setLayout(self.layout)
        self.send_callback = send_callback
        self.send_button.clicked.connect(self.send_message)

    def send_message(self):
        """
        Envía el mensaje escrito en la caja de texto.
        """
        message = self.input.text()
        if message:
            self.send_callback(message)
            self.chat_area.append(f"Tú: {message}")
            self.input.clear()

    def display_message(self, sender, message):
        """
        Muestra un mensaje recibido en el área de chat.
        """
        self.chat_area.append(f"{sender}: {message}")
