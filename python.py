import random
import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def desenhar_forca(erros):
    estagios = [
        """
           +---+
           |   |
               |
               |
               |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
               |
               |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
           |   |
               |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
          /|   |
               |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
               |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
          /    |
               |
         =========
        """,
        """
           +---+
           |   |
           O   |
          /|\\  |
          / \\  |
               |
         =========
        """
    ]
    return estagios[erros]

def jogar():
    palavras = ["PYTHON", "PROGAMA", "COMPUTADOR", "INTERNET", "TECLADO"]
    palavra_secreta = random.choice(palavras)
    letras_descobertas = ["_" for _ in palavra_secreta]
    letras_tentadas = []
    erros = 0

    while erros < 6:
        limpar_tela()
        print("✨ JOGO DA FORCA EM PYTHON ✨")
        print(desenhar_forca(erros))
        
        # Exibe a palavra com os espaços
        print(f"Palavra: {' '.join(letras_descobertas)}")
        print(f"Letras já tentadas: {', '.join(letras_tentadas)}")
        print(f"Tentativas restantes: {6 - erros}")
        print("-" * 30)

        # Verifica vitória
        if "_" not in letras_descobertas:
            print("🎉 PARABÉNS! Você salvou o bonequinho e venceu!")
            break

        chute = input("Digite uma letra: ").upper().strip()

        if len(chute) != 1 or not chute.isalpha():
            print("⚠️ Por favor, digite apenas uma letra válida!")
            input("\nPressione Enter para continuar...")
            continue

        if chute in letras_tentadas:
            print("⚠️ Você já tentou essa letra!")
            input("\nPressione Enter para continuar...")
            continue

        letras_tentadas.append(chute)

        if chute in palavra_secreta:
            for i, letra in enumerate(palavra_secreta):
                if letra == chute:
                    letras_descobertas[i] = chute
        else:
            erros += 1

    if erros == 6:
        limpar_tela()
        print("💥 GAME OVER!")
        print(desenhar_forca(erros))
        print(f"A palavra correta era: {palavra_secreta}")

if __name__ == "__main__":
    jogar()