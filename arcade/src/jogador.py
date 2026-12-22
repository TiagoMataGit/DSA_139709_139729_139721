# dados de um jogador
class Jogador:
    def __init__(self, username, nome, criacao, ultima):
        self._username = username
        self._nome = nome
        self._criacao = criacao
        self._ultima = ultima

    def get_username(self):
        return self._username

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        # a vírgula não é aceite porque separa os campos no ficheiro
        if nome == "" or "," in nome:
            return False
        self._nome = nome
        return True

    def set_ultima(self, data):
        self._ultima = data

    def para_linha(self):
        return self._username + "," + self._nome + "," + self._criacao + "," + self._ultima

    def __str__(self):
        return ("Utilizador: " + self._username + "\nNome: " + self._nome
                + "\nData de criação: " + self._criacao
                + "\nÚltima utilização: " + self._ultima)
