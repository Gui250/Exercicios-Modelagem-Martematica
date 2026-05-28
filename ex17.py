
class ContaBancaria:

    # Método construtor
    def __init__(self, numero_conta, titular):

        # Número da conta
        self.numero_conta = numero_conta

        # Nome do titular
        self.titular = titular

        # Saldo inicial da conta
        self.saldo = 0

    # Método para depositar dinheiro
    def depositar(self, valor):

        # Verifica se o valor é positivo
        if valor > 0:

            # Soma no saldo
            self.saldo += valor

            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")

        else:
            print("Valor inválido para depósito.")

    # Método para sacar dinheiro
    def sacar(self, valor):

        # Verifica se há saldo suficiente
        if valor <= self.saldo:

            # Remove o valor do saldo
            self.saldo -= valor

            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")

        else:
            print("Saldo insuficiente.")

    # Método para consultar saldo
    def verificar_saldo(self):

        print(f"Saldo atual: R$ {self.saldo:.2f}")

class Cliente:

    # Método construtor
    def __init__(self, nome, cpf):

        # Nome do cliente
        self.nome = nome

        # CPF do cliente
        self.cpf = cpf

        # Lista de contas bancárias
        self.contas = []

    # Método para adicionar conta
    def adicionar_conta(self, conta):

        self.contas.append(conta)

        print(f"Conta {conta.numero_conta} adicionada ao cliente {self.nome}.")



class Banco:

    # Método construtor
    def __init__(self, nome_banco):

        # Nome do banco
        self.nome_banco = nome_banco

        # Lista de clientes
        self.clientes = []

    # Método para adicionar cliente
    def adicionar_cliente(self, cliente):

        self.clientes.append(cliente)

        print(f"Cliente {cliente.nome} cadastrado com sucesso!")

    # Método para buscar conta pelo número
    def buscar_conta(self, numero_conta):

        # Percorre todos os clientes
        for cliente in self.clientes:

            # Percorre as contas do cliente
            for conta in cliente.contas:

                # Verifica se encontrou a conta
                if conta.numero_conta == numero_conta:

                    return conta

        # Caso não encontre
        return None




# Criando banco
banco = Banco("Banco Python")

# Criando clientes
cliente1 = Cliente("Guilherme", "123.456.789-00")
cliente2 = Cliente("Ana", "987.654.321-00")

# Adicionando clientes no banco
banco.adicionar_cliente(cliente1)
banco.adicionar_cliente(cliente2)

# Criando contas
conta1 = ContaBancaria("0001", "Guilherme")
conta2 = ContaBancaria("0002", "Ana")

# Associando contas aos clientes
cliente1.adicionar_conta(conta1)
cliente2.adicionar_conta(conta2)

# Operações bancárias
conta1.depositar(1000)
conta1.sacar(250)
conta1.verificar_saldo()

print()

conta2.depositar(500)
conta2.verificar_saldo()

print()

# Buscando conta no banco
conta_encontrada = banco.buscar_conta("0001")

if conta_encontrada:
    print("Conta encontrada!")
    conta_encontrada.verificar_saldo()
else:
    print("Conta não encontrada.")