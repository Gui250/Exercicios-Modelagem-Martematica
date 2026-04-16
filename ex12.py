# Gerador de senhas aleatorias

import random
import string

def gerar_senha(comprimento):
    senha = ""
    for i in range(comprimento):
        senha += random.choice(string.ascii_letters)

    print(senha)


gerar_senha(5)