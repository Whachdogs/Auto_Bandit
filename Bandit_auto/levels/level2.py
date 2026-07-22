import paramiko
import json
from assets.comand import ejecutar


# Cargar contraseñas
with open("data/passwords.json", "r") as file:
    passwords = json.load(file)


# Configuración del nivel
HOST = "bandit.labs.overthewire.org"
PORT = 2220

USER = "bandit2"  # Cambiar por el nivel
PASSWORD = passwords[USER]


def run():
    print("Level 2")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    client.connect(
        hostname=HOST,
        port=PORT,
        username=USER,
        password=PASSWORD
    )



    resultado = ejecutar(client, "cat -- -spaces in this filename-")

    print(resultado)


    client.close()
