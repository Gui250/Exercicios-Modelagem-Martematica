# Importa as bibliotecas necessárias
import requests
from bs4 import BeautifulSoup

# URL do site de notícias
url = "https://g1.globo.com/"

# Faz a requisição HTTP para obter o conteúdo da página
response = requests.get(url)

# Verifica se a requisição foi bem-sucedida
if response.status_code == 200:

    # Faz o parse do HTML da página
    soup = BeautifulSoup(response.text, "html.parser")

    # Procura os títulos das notícias
    # No G1 geralmente os títulos possuem a classe 'feed-post-link'
    titulos = soup.find_all("a", class_="feed-post-link")

    # Cria o arquivo de texto
    with open("noticias.txt", "w", encoding="utf-8") as arquivo:

        # Percorre os títulos encontrados
        for i, titulo in enumerate(titulos, start=1):

            # Obtém o texto do título
            texto = titulo.get_text(strip=True)

            # Exibe no terminal
            print(f"{i}. {texto}")

            # Salva no arquivo
            arquivo.write(f"{i}. {texto}\n")

    print("\nTítulos salvos no arquivo noticias.txt")

else:
    print("Erro ao acessar o site.")