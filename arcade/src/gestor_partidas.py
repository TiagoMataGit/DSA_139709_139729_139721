from partida import Partida
from utils import agora, ler_linhas, escrever

CABECALHO = "jogo_id,username,data,pontuacao"


# guarda as partidas numa lista e no partidas.csv
class GestorPartidas:
    def __init__(self):
        self._partidas = []
        linhas = ler_linhas("partidas.csv")
        if linhas is None:
            escrever("partidas.csv", CABECALHO + "\n", "w")
        else:
            for linha in linhas:
                campos = linha.split(",")
                if linha == "" or linha == CABECALHO or len(campos) != 4:
                    continue
                try:
                    jogo = campos[0]
                    username = campos[1]
                    data = campos[2]
                    pontos = int(campos[3])
                    self._partidas.append(Partida(jogo, username, data, pontos))
                except ValueError:
                    print("Linha inválida ignorada:", linha)

    def registar(self, jogo, username, pontos):
        partida = Partida(jogo, username, agora(), pontos)
        self._partidas.append(partida)
        escrever("partidas.csv", partida.para_linha() + "\n", "a")

    def historico(self, username, jogo):
        # jogo "" significa todos os jogos
        lista = []
        for partida in self._partidas:
            if partida.get_username() == username:
                if jogo == "" or partida.get_jogo() == jogo:
                    lista.append(partida)
        lista.reverse()  # as mais recentes primeiro
        return lista

    def ranking(self, jogo):
        # matriz: cada linha é [username, pontos]
        # todos os jogos: soma dos pontos; um jogo: melhor pontuação
        matriz = []
        for partida in self._partidas:
            if jogo != "" and partida.get_jogo() != jogo:
                continue
            encontrado = False
            for linha in matriz:
                if linha[0] == partida.get_username():
                    encontrado = True
                    if jogo == "":
                        linha[1] = linha[1] + partida.get_pontos()
                    elif partida.get_pontos() > linha[1]:
                        linha[1] = partida.get_pontos()
            if not encontrado:
                matriz.append([partida.get_username(), partida.get_pontos()])

        # ordenar do maior para o menor (bubble sort)
        # compara cada linha com a seguinte e troca se estiverem mal
        for volta in range(len(matriz)):
            for posicao in range(len(matriz) - 1):
                pontos_atual = matriz[posicao][1]
                pontos_seguinte = matriz[posicao + 1][1]
                if pontos_atual < pontos_seguinte:
                    temporario = matriz[posicao]
                    matriz[posicao] = matriz[posicao + 1]
                    matriz[posicao + 1] = temporario
        return matriz
