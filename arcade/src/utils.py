# Funções usadas em várias partes do programa
import os
from datetime import datetime

# pasta data, ao lado da pasta src
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(PASTA, exist_ok=True)


def caminho(nome):
    return os.path.join(PASTA, nome)


def agora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def ler_numero(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))
            if numero >= minimo and numero <= maximo:
                return numero
            print("O número tem de estar entre", minimo, "e", maximo)
        except ValueError:
            print("Tem de escrever um número inteiro.")


def mostrar_menu(titulo, opcoes, zero="Voltar"):
    # a opção 0 é "Voltar", ou "Sair" nos menus iniciais
    print("\n---", titulo, "---")
    for i in range(len(opcoes)):
        print(i + 1, "-", opcoes[i])
    print("0 -", zero)
    return ler_numero("Opção: ", 0, len(opcoes))


def ler_linhas(nome):
    # devolve as linhas do ficheiro, ou None se o ficheiro não existir
    try:
        ficheiro = open(caminho(nome), "r", encoding="utf-8", errors="replace")
        linhas = ficheiro.read().split("\n")
        ficheiro.close()
        return linhas
    except FileNotFoundError:
        return None


def escrever(nome, texto, modo):
    # modo "w" escreve de novo, modo "a" acrescenta no fim
    try:
        if modo == "a":
            # se a última linha não acabou, muda de linha antes de acrescentar
            linhas = ler_linhas(nome)
            if linhas is not None and linhas[-1] != "":
                texto = "\n" + texto
        ficheiro = open(caminho(nome), modo, encoding="utf-8")
        ficheiro.write(texto)
        ficheiro.close()
    except OSError:
        print("Não foi possível guardar o ficheiro", nome)
