import random

from utils import ler_linhas, escrever

ALFABETO = "abcdefghijklmnopqrstuvwxyz"
INICIAIS = "programa\ncomputador\nteclado\njanela\nescola\nfutebol\nelefante\nmontanha\nlaranja\nguitarra\n"


class Forca:
    def get_name(self):
        return "Jogo da Forca"

    def get_instructions(self):
        return ("Objetivo: descobrir a palavra escondida.\n"
                "Regras: palavras sem acentos.\n"
                "Interação: escreve uma letra de cada vez.\n"
                "Vitória: descobrir todas as letras. Derrota: 8 erros.\n"
                "Pontuação: vitória 100 menos 12 por erro; derrota 0.")

    def _carregar_palavras(self):
        linhas = ler_linhas("words.txt")
        if linhas is None:
            escrever("words.txt", INICIAIS, "w")
            linhas = INICIAIS.split("\n")
        palavras = []
        for linha in linhas:
            palavra = linha.strip().lower()
            valida = palavra != ""
            for letra in palavra:
                if letra not in ALFABETO:
                    valida = False
            if valida:
                palavras.append(palavra)
        return palavras

    def play(self):
        palavras = self._carregar_palavras()
        if len(palavras) == 0:
            print("Não há palavras em words.txt.")
            return None

        palavra = palavras[random.randint(0, len(palavras) - 1)]
        usadas = []
        erros = 0
        ganhou = False
        while erros < 8 and not ganhou:
            estado = ""
            for letra in palavra:
                if letra in usadas:
                    estado = estado + letra + " "
                else:
                    estado = estado + "_ "
            print("\nPalavra:", estado)
            print("Letras usadas:", usadas)
            print("Erros:", erros, "de 8")

            letra = input("Letra: ").strip().lower()
            if len(letra) != 1 or letra not in ALFABETO:
                print("Escreve apenas uma letra.")
            elif letra in usadas:
                print("Já usaste essa letra.")
            else:
                usadas.append(letra)
                if letra in palavra:
                    print("Letra correta.")
                    ganhou = True
                    for letra_da_palavra in palavra:
                        if letra_da_palavra not in usadas:
                            ganhou = False
                else:
                    print("Letra errada.")
                    erros = erros + 1

        print("A palavra era:", palavra)
        if ganhou:
            print("Ganhaste!")
            return 100 - erros * 12
        print("Perdeste.")
        return 0


# usada pelo catálogo para criar o jogo
def criar():
    return Forca()
