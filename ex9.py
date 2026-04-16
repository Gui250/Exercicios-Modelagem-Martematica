# resolvendo por recursividade

def fatorial(numero):
    if numero == 0:
        return 1
    else:
        return numero * fatorial(numero -1)


print(fatorial(5))