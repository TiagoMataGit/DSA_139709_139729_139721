# Início do programa
from arcade import Arcade

try:
    arcade = Arcade()
    arcade.executar()
except (KeyboardInterrupt, EOFError):
    print("\nPrograma terminado.")
