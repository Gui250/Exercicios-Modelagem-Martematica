import random

class Palavra:

    def __init__(self):

        # Lista de palavras possíveis
        self.lista_palavras = [
            "python",
            "computador",
            "programacao",
            "desenvolvedor",
            "algoritmo"
        ]

        # Escolhe uma palavra aleatória
        self.palavra_secreta = random.choice(self.lista_palavras)

        # Lista para armazenar letras acertadas
        self.letras_acertadas = []

    # Método para exibir a palavra parcialmente
    def exibir_palavra(self):

        palavra_formatada = ""

        # Percorre cada letra da palavra secreta
        for letra in self.palavra_secreta:

            # Verifica se a letra já foi acertada
            if letra in self.letras_acertadas:
                palavra_formatada += letra + " "
            else:
                palavra_formatada += "_ "

        return palavra_formatada

    # Método para verificar se a letra existe
    def verificar_letra(self, letra):

        # Se a letra existir na palavra
        if letra in self.palavra_secreta:

            # Adiciona na lista de acertos
            self.letras_acertadas.append(letra)

            return True

        return False

    # Método para verificar vitória
    def venceu(self):

        # Verifica se todas as letras foram acertadas
        for letra in self.palavra_secreta:

            if letra not in self.letras_acertadas:
                return False

        return True


# =========================================
# CLASSE JOGADOR
# =========================================

class Jogador:

    def __init__(self, nome):

        self.nome = nome
        self.tentativas = 6

    # Método para reduzir tentativas
    def perder_tentativa(self):

        self.tentativas -= 1



class Jogo:

    def __init__(self):

        # Solicita nome do jogador
        nome = input("Digite seu nome: ")

        # Cria jogador
        self.jogador = Jogador(nome)

        # Cria palavra secreta
        self.palavra = Palavra()

    # Método principal do jogo
    def iniciar(self):

        print("\n===== JOGO DA FORCA =====")

        # Enquanto houver tentativas
        while self.jogador.tentativas > 0:

            # Exibe palavra atual
            print("\nPalavra:", self.palavra.exibir_palavra())

            # Exibe tentativas restantes
            print(f"Tentativas restantes: {self.jogador.tentativas}")

            # Solicita letra
            letra = input("Digite uma letra: ").lower()

            # Verifica letra
            if self.palavra.verificar_letra(letra):

                print("Letra correta!")

            else:

                print("Letra incorreta!")
                self.jogador.perder_tentativa()

            # Verifica vitória
            if self.palavra.venceu():

                print("\nParabéns! Você venceu!")
                print(f"A palavra era: {self.palavra.palavra_secreta}")

                return

        # Caso perca o jogo
        print("\nGame Over!")
        print(f"A palavra era: {self.palavra.palavra_secreta}")




jogo = Jogo()
jogo.iniciar()