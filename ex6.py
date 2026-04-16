lista_compras = []


def adicionar(item):
    lista_compras.append(item)

def remover(item):
    lista_compras.remove(item)

def imprimir(lista_compras):
    for item in lista_compras:
        print(item)



adicionar("Maçã")
adicionar("Banana")
imprimir(lista_compras)
remover("Banana")
imprimir(lista_compras)