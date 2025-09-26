"""
config.py
Archivo de configuración para LinkChat. Permite modificar los parámetros desde consola.
"""
import argparse

# Definición de argumentos de consola
parser = argparse.ArgumentParser(description="Configuración de LinkChat")
parser.add_argument('--local_ip', type=str, default="127.0.0.1", help="IP local")
parser.add_argument('--local_port', type=int, default=5000, help="Puerto local")
parser.add_argument('--dest_ip', type=str, default="127.0.0.1", help="IP destino")
parser.add_argument('--dest_port', type=int, default=5001, help="Puerto destino")
parser.add_argument('--usuario', type=str, default="Usuario1", help="Nombre de usuario")

args = parser.parse_args()

LOCAL_IP = args.local_ip
LOCAL_PORT = args.local_port
DEST_IP = args.dest_ip
DEST_PORT = args.dest_port
USUARIO = args.usuario
