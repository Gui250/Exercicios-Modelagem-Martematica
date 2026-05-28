import csv

# Lista para armazenar os dados do CSV
dados = []

# Função responsável por ler o CSV
def ler_csv(arquivo):

    # Abre o arquivo CSV
    with open(arquivo, mode="r", encoding="utf-8") as f:

        # Lê o CSV como dicionário
        arquivo_csv = csv.DictReader(f)

        # Percorre cada linha
        for row in arquivo_csv:

            # Exibe a linha
            print(row)

            # Adiciona na lista
            dados.append(row)

    # Retorna a lista completa
    return dados


# Função para processar os dados
def processar_dados():

    # Recebe os dados do CSV
    file = ler_csv("./vendas.csv")

    print("\n===== RELATÓRIO =====")

    # Variável para armazenar o total das vendas
    total_vendas = 0

    # Dicionário para contar quantidade vendida
    produtos = {}

    # Percorre cada item da lista
    for item in file:

        produto = item["Produto"]
        quantidade = int(item["Quantidade"])
        preco = float(item["Preco"])

        # Calcula o valor da venda
        valor_venda = quantidade * preco

        # Soma no total geral
        total_vendas += valor_venda

        # Soma quantidade por produto
        if produto in produtos:
            produtos[produto] += quantidade
        else:
            produtos[produto] = quantidade

    # Descobre o produto mais vendido
    produto_mais_vendido = max(produtos, key=produtos.get)

    # Exibe os resultados
    print(f"Total de vendas: R$ {total_vendas:.2f}")
    print(f"Produto mais vendido: {produto_mais_vendido}")
    print(f"Quantidade vendida: {produtos[produto_mais_vendido]}")


# Executa o programa
processar_dados()