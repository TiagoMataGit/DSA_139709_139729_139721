from jogador import Jogador
from utils import agora, ler_linhas, escrever

CABECALHO = "username,nome,data_criacao,ultima_utilizacao"


# guarda os jogadores numa lista e no jogadores.csv
class GestorJogadores:
    def __init__(self):
        self._jogadores = []
        self._invalidas = []  # linhas erradas: guardadas para não se perderem
        linhas = ler_linhas("jogadores.csv")
        if linhas is None:
            self.guardar()
        else:
            for linha in linhas:
                campos = linha.split(",")
                if linha == "" or linha == CABECALHO:
                    continue
                if len(campos) == 4 and self.username_valido(campos[0]):
                    username = campos[0]
                    nome = campos[1]
                    criacao = campos[2]
                    ultima = campos[3]
                    jogador = Jogador(username, nome, criacao, ultima)
                    self._jogadores.append(jogador)
                else:
                    self._invalidas.append(linha)

    def guardar(self):
        texto = CABECALHO + "\n"
        for jogador in self._jogadores:
            texto = texto + jogador.para_linha() + "\n"
        for linha in self._invalidas:
            texto = texto + linha + "\n"
        escrever("jogadores.csv", texto, "w")

    def username_valido(self, username):
        return len(username) >= 3 and len(username) <= 15 and username.isalnum()

    def procurar(self, username):
        for jogador in self._jogadores:
            if jogador.get_username().lower() == username.lower():
                return jogador
        return None

    def criar(self, username, nome):
        data = agora()
        jogador = Jogador(username, username, data, data)
        jogador.set_nome(nome)  # se for inválido fica o username
        self._jogadores.append(jogador)
        self.guardar()
        return jogador

    def get_usernames(self):
        nomes = []
        for jogador in self._jogadores:
            nomes.append(jogador.get_username())
        nomes.sort()
        return nomes
