def ejecutar(client, comando):
    stdin, stdout, stderr = client.exec_command(comando)

    return stdout.read().decode()
