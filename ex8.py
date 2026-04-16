nome = input("Digite seu nome: ")
email = input("Digite seu email: ")
contado = input("Digite seu contato: ")

dict_contato = [{"nome": nome, "email": email, "contato": contado}]

def buscar_dados(dict_contato, busca):
    if busca in dict_contato:
        return dict_contato[busca]


def adicionar(nome, email, contato):
    nome = input("Digite seu nome: ")
    email = input("Digite seu email: ")
    contato = input("Digite seu contato: ")

    dict_contato.append({"nome": nome, "email": email, "contato": contato})

def listar(dict_contato):
    for nome, email, contato in dict_contato:
        print(f"{nome} - {email} - {contato}")


