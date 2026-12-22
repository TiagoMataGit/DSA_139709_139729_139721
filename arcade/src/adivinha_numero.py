import random

from utils import ler_numero


class AdivinhaNumero:
    def get_name(self):
        return "Adivinha o Número"

    def get_instructions(self):
        return ("Objetivo: descobrir o número secreto entre 1 e 100.\n"
                "Regras: depois de cada tentativa sabes se o número é maior ou menor.\n"
                "Interação: escreve um número inteiro.\n"
                "Vitória: acertar no número.\n"
                "Pontuação: 100, menos 10 por cada tentativa extra (mínimo 10).")

    def play(self):
        secreto = random.randint(1, 100)
        tentativas = 0
        palpite = 0
        while palpite != secreto:
            palpite = ler_numero("Número (1 a 100): ", 1, 100)
            tentativas = tentativas + 1
            if palpite < secreto:
                print("O número secreto é superior.")
            elif palpite > secreto:
                print("O número secreto é inferior.")
        print("Acertaste! Tentativas:", tentativas)
        pontos = 100 - (tentativas - 1) * 10
        if pontos < 10:
            pontos = 10
        return pontos


# usada pelo catálogo para criar o jogo
def criar():
    return AdivinhaNumero()
