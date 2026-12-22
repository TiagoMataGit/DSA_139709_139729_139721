import random

from utils import ler_numero


class JogoGalo:
    def get_name(self):
        return "Jogo do Galo"

    def get_instructions(self):
        return ("Objetivo: fazer três X em linha, coluna ou diagonal.\n"
                "Regras: tu és o X, o computador é o O.\n"
                "Interação: escolhe linha e coluna (1 a 3).\n"
                "Vitória: três em linha. Empate: tabuleiro cheio.\n"
                "Pontuação: vitória 100, empate 50, derrota 10.")

    def _mostrar(self, tabuleiro):
        print()
        for linha in tabuleiro:
            print(linha[0], "|", linha[1], "|", linha[2])

    def _tres_iguais(self, casa1, casa2, casa3, simbolo):
        return casa1 == simbolo and casa2 == simbolo and casa3 == simbolo

    def _venceu(self, tabuleiro, simbolo):
        # ver as 3 linhas
        for linha in range(3):
            if self._tres_iguais(tabuleiro[linha][0], tabuleiro[linha][1], tabuleiro[linha][2], simbolo):
                return True

        # ver as 3 colunas
        for coluna in range(3):
            if self._tres_iguais(tabuleiro[0][coluna], tabuleiro[1][coluna], tabuleiro[2][coluna], simbolo):
                return True

        # ver as 2 diagonais
        if self._tres_iguais(tabuleiro[0][0], tabuleiro[1][1], tabuleiro[2][2], simbolo):
            return True
        if self._tres_iguais(tabuleiro[0][2], tabuleiro[1][1], tabuleiro[2][0], simbolo):
            return True

        return False

    def play(self):
        # matriz 3x3, o ponto é uma casa livre
        tabuleiro = [[".", ".", "."], [".", ".", "."], [".", ".", "."]]
        jogadas = 0
        while True:
            self._mostrar(tabuleiro)
            linha = ler_numero("Linha (1 a 3): ", 1, 3) - 1
            coluna = ler_numero("Coluna (1 a 3): ", 1, 3) - 1
            if tabuleiro[linha][coluna] != ".":
                print("Casa ocupada.")
                continue
            tabuleiro[linha][coluna] = "X"
            jogadas = jogadas + 1
            if self._venceu(tabuleiro, "X"):
                self._mostrar(tabuleiro)
                print("Ganhaste!")
                return 100
            if jogadas == 9:
                self._mostrar(tabuleiro)
                print("Empate.")
                return 50

            # o computador escolhe uma casa livre ao acaso
            linha = random.randint(0, 2)
            coluna = random.randint(0, 2)
            while tabuleiro[linha][coluna] != ".":
                linha = random.randint(0, 2)
                coluna = random.randint(0, 2)
            tabuleiro[linha][coluna] = "O"
            jogadas = jogadas + 1
            if self._venceu(tabuleiro, "O"):
                self._mostrar(tabuleiro)
                print("O computador ganhou.")
                return 10


# usada pelo catálogo para criar o jogo
def criar():
    return JogoGalo()
