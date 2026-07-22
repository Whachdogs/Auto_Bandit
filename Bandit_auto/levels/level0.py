from assets.comand import ejecutar
import paramiko
import json


with open("data/passwords.json", "r") as file:
    passwords = json.load(file)


HOST = "bandit.labs.overthewire.org"
PORT = 2220
USER = "bandit0"
PASSWORD = passwords[USER]


def run():
    print("Level 0")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    client.connect(
        hostname=HOST,
        port=PORT,
        username=USER,
        password=PASSWORD
    )

    resultado = ejecutar(client, "cat readme")

    print(resultado)

    client.close()
