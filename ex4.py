
def tabuada():
    numero = int(input("Numero para tabuada: "))
    i = 0
    while i <= 10:
        print(f"{numero} x {i} = {numero * i}")
        i += 1



if __name__ == '__main__':
    tabuada()