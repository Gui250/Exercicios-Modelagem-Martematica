## Calculadora simples

def menu():
    print("*****************")
    print("Bem vindo a Calculadora")
    print("*****************")
    print("(1) - para soma")
    print("(2) - para divisao")
    print("(3) para subtracao")
    print("(4) para multiplicar")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        print("Entrando em soma...")
        numero1 = float(input("Digite o primeiro valor: "))
        numero2 = float(input("Digite o segundo valor: "))

        soma = numero1 + numero2

        print(f"A SOMA DOS NUMEROS É {soma}")
    if opcao == 2:
        print("Entrando em divisao...")
        numero1 = float(input("Digite o primeiro valor: "))
        numero2 = float(input("Digite o segundo valor: "))

        divisao = numero1 / numero2

        print(f'A divisao dos numeros é {divisao}')

    if opcao == 3:
        print("Entrando em subtracao...")
        numero1 = float(input("Digite o primeiro valor: "))
        numero2 = float(input("Digite o segundo valor: "))

        subtracao = numero1 - numero2

        print(f'A subtracao dos numero é {subtracao}')

    if opcao == 4:
        print("Entrando em multiplicar...")
        numero1 = float(input("Digite o primeiro valor: "))
        numero2 = float(input("Digite o segundo valor: "))

        multiplicar = numero1 * numero2

        print(f'A multiplicacao é {multiplicar}')



if __name__ == '__main__':
    menu()