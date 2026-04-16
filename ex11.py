# lendo arquivos e tratando erros

try:
    with open("./test.txt", "r") as f:
        print(f.read())

except FileNotFoundError:
    print("Arquivo nao encontrado")