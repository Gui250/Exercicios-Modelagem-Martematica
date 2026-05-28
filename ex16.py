import pandas as pd


class Leitor:

    # Construtor da classe
    def __init__(self, arquivo):

        # Guarda o nome do arquivo
        self.arquivo = arquivo

        # Carrega o CSV no DataFrame
        self.df = self.carregar_dados()

    # Método responsável por carregar os dados
    def carregar_dados(self):

        # Lê o CSV
        df = pd.read_csv(self.arquivo)

        return df

    # Calcula média de idade e renda
    def calcular_media(self):

        idade_media = self.df["Idade"].mean()
        renda_media = self.df["Renda"].mean()

        return idade_media, renda_media

    # Encontra cidade com maior número de clientes
    def encontrar_cidade(self):

        cidade_mais_clientes = self.df["Cidade"].value_counts().idxmax()

        return cidade_mais_clientes

    # Filtra clientes com renda acima de um valor
    def filtrar(self, valor_minimo):

        clientes_valor_minimo = self.df[
            self.df["Renda"] > valor_minimo
        ]

        return clientes_valor_minimo


# =========================================
# UTILIZANDO A CLASSE
# =========================================

leitor = Leitor("./dados_clientes.csv")

# Média
idade_media, renda_media = leitor.calcular_media()

print("===== MÉDIAS =====")
print(f"Média de idade: {idade_media:.2f}")
print(f"Média de renda: R$ {renda_media:.2f}")

# Cidade com mais clientes
print("\n===== CIDADE COM MAIS CLIENTES =====")
print(leitor.encontrar_cidade())

# Clientes com renda acima de 4000
print("\n===== CLIENTES COM RENDA ACIMA DE 4000 =====")
print(leitor.filtrar(4000))