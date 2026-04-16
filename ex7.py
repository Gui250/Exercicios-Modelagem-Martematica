vogais = ['a', 'e', 'i', 'o', 'u']

def vogais_presentes(frase):
    contador = 0
    for i in frase.lower():
        if i in vogais:
            contador += 1
        else:
            print("Nao tem vogais")

    print(f'A frase possui {contador} vogais')


if __name__ == '__main__':
    vogais_presentes("Oi")