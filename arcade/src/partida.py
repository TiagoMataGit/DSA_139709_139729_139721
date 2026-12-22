# dados de uma partida
class Partida:
    def __init__(self, jogo, username, data, pontos):
        self._jogo = jogo
        self._username = username
        self._data = data
        self._pontos = pontos

    def get_jogo(self):
        return self._jogo

    def get_username(self):
        return self._username

    def get_pontos(self):
        return self._pontos

    def para_linha(self):
        return self._jogo + "," + self._username + "," + self._data + "," + str(self._pontos)

    def __str__(self):
        return (self._data + " | " + self._username
                + " | " + str(self._pontos) + " pontos")
