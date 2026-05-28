# Função para validar CPF
def validar_cpf(cpf):
    """
    Retorna True se o CPF for válido
    Retorna False se o CPF for inválido
    """

    # Remove pontos e traços caso existam
    cpf = cpf.replace(".", "").replace("-", "")

    # Verifica se possui 11 dígitos
    if len(cpf) != 11 or not cpf.isdigit():
        return False

    # Verifica CPFs com todos os números iguais
    if cpf == cpf[0] * 11:
        return False

    # Validação do primeiro dígito

    soma = 0

    # Multiplica os 9 primeiros dígitos por pesos de 10 até 2
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    # Calcula o resto da divisão
    resto = (soma * 10) % 11

    # Se o resultado for 10, considera 0
    if resto == 10:
        resto = 0

    # Verifica se o primeiro dígito é válido
    if resto != int(cpf[9]):
        return False

    # Validação do segundo dígito

    soma = 0

    # Multiplica os 10 primeiros dígitos por pesos de 11 até 2
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    # Calcula o resto da divisão
    resto = (soma * 10) % 11

    # Se o resultado for 10, considera 0
    if resto == 10:
        resto = 0

    # Verifica se o segundo dígito é válido
    if resto != int(cpf[10]):
        return False

    # Se passou por todas as verificações, o CPF é válido
    return True


cpf = input("Digite um CPF: ")

if validar_cpf(cpf):
    print("CPF válido!")
else:
    print("CPF inválido!")