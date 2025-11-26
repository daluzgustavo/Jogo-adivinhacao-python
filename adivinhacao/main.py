import random
import json
from colorama import Fore, Style, init

init(autoreset=True)

ARQUIVO = "recordes.json"


def carregar_recordes():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return {}

def salvar_recordes(recordes):
    with open(ARQUIVO, "w") as f:
        json.dump(recordes, f, indent=4)

def jogar():
    print(Fore.CYAN + "=== JOGO DE ADIVINHAÇÃO ===")

    nome = input(Fore.YELLOW + "Digite o nome do jogador: ").strip()

    recordes = carregar_recordes()

    recorde_jogador = recordes.get(nome, None)

    if recorde_jogador is None:
        print(Fore.MAGENTA + f"Bem-vindo, {nome}! Você ainda não tem recorde.")
    else:
        print(Fore.MAGENTA + f"Seu recorde atual é: {recorde_jogador} tentativa(s).")

    numero_secreto = random.randint(1, 100)
    limite_tentativas = 10
    tentativas = 0

    print(Fore.CYAN + f"\nVocê tem {limite_tentativas} tentativas para acertar o número entre 1 e 100.\n")

    while tentativas < limite_tentativas:
        try:
            chute = int(input(Fore.WHITE + f"Tentativa {tentativas + 1}: "))
        except:
            print(Fore.RED + "Digite um número válido!")
            continue

        tentativas += 1

        if chute == numero_secreto:
            print(Fore.GREEN + "\n🎉 Parabéns! Você acertou! 🎉")
            print(Fore.GREEN + f"Número secreto: {numero_secreto}")
            print(Fore.GREEN + f"Tentativas usadas: {tentativas}")

            if (recorde_jogador is None) or (tentativas < recorde_jogador):
                print(Fore.YELLOW + "\n🏆 Novo recorde!")
                recordes[nome] = tentativas
                salvar_recordes(recordes)

            break

        elif chute < numero_secreto:
            print(Fore.BLUE + "O número é MAIOR!")
        else:
            print(Fore.BLUE + "O número é MENOR!")

    else:
        print(Fore.RED + "\n😢 Você perdeu!")
        print(Fore.RED + f"O número secreto era {numero_secreto}")

if __name__ == "__main__":
    while True:
        jogar()
        op = input(Fore.YELLOW + "\nDeseja jogar novamente? (s/n): ").lower()
        if op != "s":
            print(Fore.CYAN + "Até a próxima!")
            break
