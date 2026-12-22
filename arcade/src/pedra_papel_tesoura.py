import random

from utils import ler_numero


class PedraPapelTesoura:
    def get_name(self):
        return "Pedra, Papel ou Tesoura"

    def get_instructions(self):
        return ("Objetivo: vencer o computador.\n"
                "Regras: Pedra vence Tesoura, Tesoura vence Papel, Papel vence Pedra.\n"
                "Interação: escolhe 1, 2 ou 3.\n"
                "Vitória: quem chegar primeiro a 3 vitórias.\n"
                "Pontuação: 30 por ronda ganha, menos 10 por ronda perdida,\n"
                "mais 10 se venceres a partida (mínimo 0).")

    def _jogador_ganha(self, jogador, computador):
        if jogador == "Pedra" and computador == "Tesoura":
            return True
        if jogador == "Tesoura" and computador == "Papel":
            return True
        if jogador == "Papel" and computador == "Pedra":
            return True
        return False

    def play(self):
        opcoes = ["Pedra", "Papel", "Tesoura"]
        vitorias = 0
        derrotas = 0
        while vitorias < 3 and derrotas < 3:
            print("\n1 - Pedra, 2 - Papel, 3 - Tesoura")
            escolha = ler_numero("Escolha: ", 1, 3)
            jogador = opcoes[escolha - 1]  # a lista começa no 0
            computador = opcoes[random.randint(0, 2)]
            print("Tu:", jogador, "| Computador:", computador)
            if jogador == computador:
                print("Empate.")
            elif self._jogador_ganha(jogador, computador):
                print("Ganhaste a ronda.")
                vitorias = vitorias + 1
            else:
                print("Perdeste a ronda.")
                derrotas = derrotas + 1
            print("Resultado:", vitorias, "-", derrotas)

        pontos = vitorias * 30 - derrotas * 10
        if vitorias == 3:
            print("Venceste a partida!")
            pontos = pontos + 10
        else:
            print("O computador venceu.")
        if pontos < 0:
            pontos = 0
        return pontos


# usada pelo catálogo para criar o jogo
def criar():
    return PedraPapelTesoura()
