# Menus da plataforma
from catalogo import Catalogo
from gestor_jogadores import GestorJogadores
from gestor_partidas import GestorPartidas
from utils import agora, mostrar_menu


class Arcade:
    def __init__(self):
        self._jogadores = GestorJogadores()
        self._partidas = GestorPartidas()
        self._catalogo = Catalogo()
        self._jogador = None

    # ciclo principal: só termina quando se escolhe Sair
    def executar(self):
        print("Bem-vindo ao ARCADE")
        sair = False
        while not sair:
            if self._jogador is None:
                sair = self._identificar()
            else:
                sair = self._menu_principal()
        print("Até à próxima!")

    # criar ou selecionar um jogador
    def _identificar(self):
        opcao = mostrar_menu("Identificação", ["Criar jogador", "Selecionar jogador"], "Sair")
        if opcao == 1:
            username = input("Nome de utilizador (3 a 15 letras ou números): ").strip()
            if not self._jogadores.username_valido(username):
                print("Nome inválido.")
            elif self._jogadores.procurar(username) is not None:
                print("Esse nome já existe.")
            else:
                nome = input("Nome para apresentação: ").strip()
                self._jogador = self._jogadores.criar(username, nome)
        elif opcao == 2:
            nomes = self._jogadores.get_usernames()
            if len(nomes) == 0:
                print("Ainda não há jogadores.")
            else:
                escolha = mostrar_menu("Jogadores", nomes)
                if escolha != 0:
                    self._jogador = self._jogadores.procurar(nomes[escolha - 1])
                    self._jogador.set_ultima(agora())
                    self._jogadores.guardar()
        return opcao == 0

    def _menu_principal(self):
        opcoes = ["Jogar", "Histórico", "Estatísticas", "Rankings",
                  "Gerir perfil", "Mudar de jogador"]
        opcao = mostrar_menu("Menu Principal (" + self._jogador.get_nome() + ")", opcoes, "Sair")
        if opcao == 1:
            self._menu_jogar()
        elif opcao == 2:
            self._menu_historico()
        elif opcao == 3:
            self._estatisticas()
        elif opcao == 4:
            self._menu_rankings()
        elif opcao == 5:
            self._menu_perfil()
        elif opcao == 6:
            self._jogador = None
        return opcao == 0

    def _escolher_jogo(self):
        jogos = self._catalogo.get_jogos()
        nomes = []
        for info in jogos:
            nomes.append(info.get_jogo().get_name())
        opcao = mostrar_menu("Jogos", nomes)
        if opcao == 0:
            return None
        return jogos[opcao - 1]

    def _menu_jogar(self):
        info = self._escolher_jogo()
        if info is None:
            return
        print()
        print(info)
        opcao = -1
        while opcao != 0:
            opcao = mostrar_menu(info.get_jogo().get_name(), ["Iniciar partida", "Ver instruções"])
            if opcao == 1:
                self._jogar(info)
                opcao = 0
            elif opcao == 2:
                print("\n--- Instruções ---")
                print(info.get_jogo().get_instructions())
                input("\nCarrega em Enter para continuar...")

    # joga, regista a partida e pergunta se quer repetir
    def _jogar(self, info):
        opcao = 1
        while opcao == 1:
            print("Jogador:", self._jogador.get_nome())
            pontos = info.get_jogo().play()
            if pontos is None:  # a partida não se realizou
                return
            self._partidas.registar(info.get_id(), self._jogador.get_username(), pontos)
            print("Jogo:", info.get_jogo().get_name())
            print("Pontuação obtida:", pontos)
            opcao = mostrar_menu("Fim da partida", ["Jogar novamente"])

    def _menu_historico(self):
        opcao = -1
        while opcao != 0:
            opcao = mostrar_menu("Histórico", ["Todas as partidas", "Filtrar por jogo"])
            if opcao == 0:
                return
            jogo = ""
            if opcao == 2:
                info = self._escolher_jogo()
                if info is None:
                    continue
                jogo = info.get_id()
            lista = self._partidas.historico(self._jogador.get_username(), jogo)
            print("\n--- Resultado do Histórico ---")
            if len(lista) == 0:
                print("Não há partidas.")
            for partida in lista:
                print(self._catalogo.get_nome(partida.get_jogo()), "|", partida)
            input("\nCarrega em Enter para continuar...")

    # partidas, melhor, média e total de cada jogo
    def _estatisticas(self):
        total_partidas = 0
        print("\n--- Estatísticas ---")
        for info in self._catalogo.get_jogos():
            lista = self._partidas.historico(self._jogador.get_username(), info.get_id())
            if len(lista) == 0:
                continue
            total = 0
            melhor = 0
            for partida in lista:
                total = total + partida.get_pontos()
                if partida.get_pontos() > melhor:
                    melhor = partida.get_pontos()
            total_partidas = total_partidas + len(lista)
            print("\n" + info.get_jogo().get_name())
            print("Partidas:", len(lista), "| Melhor:", melhor,
                  "| Média:", round(total / len(lista), 1), "| Total:", total)
        print("\nTotal de partidas:", total_partidas)
        input("\nCarrega em Enter para continuar...")

    def _menu_rankings(self):
        opcao = -1
        while opcao != 0:
            opcao = mostrar_menu("Rankings", ["Todos os jogos", "Filtrar por jogo"])
            if opcao == 0:
                return
            jogo = ""
            if opcao == 2:
                info = self._escolher_jogo()
                if info is None:
                    continue
                jogo = info.get_id()
            matriz = self._partidas.ranking(jogo)
            print("\n--- Ranking ---")
            if len(matriz) == 0:
                print("Ainda não há resultados.")
            posicao = 1
            for linha in matriz:
                username = linha[0]
                pontos = linha[1]
                print(posicao, "º", username, "-", pontos, "pontos")
                posicao = posicao + 1
            input("\nCarrega em Enter para continuar...")

    def _menu_perfil(self):
        opcao = -1
        while opcao != 0:
            opcao = mostrar_menu("Perfil", ["Ver dados", "Alterar nome"])
            if opcao == 1:
                print("\n--- Dados do Perfil ---")
                print(self._jogador)
                input("\nCarrega em Enter para continuar...")
            elif opcao == 2:
                if self._jogador.set_nome(input("Novo nome: ").strip()):
                    self._jogadores.guardar()
                    print("Nome alterado.")
                else:
                    print("Nome inválido (não pode ser vazio nem ter vírgulas).")
                input("\nCarrega em Enter para continuar...")