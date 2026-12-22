# Lista dos jogos disponíveis (informação em jogos.json)
import json

from utils import caminho, escrever

JOGOS_INICIAIS = """[
    {"id": "adivinha", "modulo": "adivinha_numero", "descricao": "Descobre o número secreto."},
    {"id": "ppt", "modulo": "pedra_papel_tesoura", "descricao": "Joga contra o computador."},
    {"id": "forca", "modulo": "forca", "descricao": "Descobre a palavra escondida."},
    {"id": "galo", "modulo": "jogo_galo", "descricao": "Faz três em linha."}
]
"""


class InfoJogo:
    def __init__(self, jogo_id, modulo, descricao, jogo):
        self._id = jogo_id
        self._modulo = modulo
        self._descricao = descricao
        self._jogo = jogo

    def get_id(self):
        return self._id

    def get_jogo(self):
        return self._jogo

    def __str__(self):
        return ("Identificador: " + self._id + "\nNome: " + self._jogo.get_name()
                + "\nDescrição: " + self._descricao + "\nMódulo: " + self._modulo + ".py")


class Catalogo:
    def __init__(self):
        self._jogos = []
        try:
            ficheiro = open(caminho("jogos.json"), "r", encoding="utf-8")
            dados = json.load(ficheiro)
            ficheiro.close()
        except FileNotFoundError:
            escrever("jogos.json", JOGOS_INICIAIS, "w")
            dados = json.loads(JOGOS_INICIAIS)
        except ValueError:
            print("O ficheiro jogos.json tem erros. São usados os jogos iniciais.")
            dados = json.loads(JOGOS_INICIAIS)

        # o ficheiro tem de ter uma lista de jogos
        if type(dados) != list:
            print("O ficheiro jogos.json tem erros. São usados os jogos iniciais.")
            dados = json.loads(JOGOS_INICIAIS)

        for item in dados:
            # um jogo com erros não aparece, mas os outros continuam a funcionar
            try:
                # __import__ é um import em que o nome do ficheiro vem de uma variável
                modulo = __import__(item["modulo"])
                jogo = modulo.criar()
                # confirma que o jogo tem os métodos obrigatórios
                jogo.get_name()
                jogo.get_instructions()
                jogo.play
                info = InfoJogo(str(item["id"]), item["modulo"], str(item["descricao"]), jogo)
                self._jogos.append(info)
            except Exception:
                print("Um jogo de jogos.json não está disponível.")

    def get_jogos(self):
        return self._jogos

    def get_nome(self, jogo_id):
        # nome do jogo a partir do identificador
        for info in self._jogos:
            if info.get_id() == jogo_id:
                return info.get_jogo().get_name()
        return jogo_id
