from bs4 import BeautifulSoup
import pandas as pd
import requests

url = "https://toscape.com"
resposta = request.get(url)
resposta.encoding = "utf-8"

sopa = BeautifulSoup(resposta.text, "html.parser")

lista_produtos = []

for item in sopa.find_all("article", class_="product_pod"):
    titulo = item.h3.a["title"]
    preco = item.find("p", class_="price_color").text
    estoque = item.find("p", class_="instock availability").text.strip()

    lista_produtos.append(
        {"Produtos": titulo, "Preco": preco, "Status": estoque}
    )

tabela = pd.DataFrame(lista_produtos)
tabela.to_excel("Catalogo_Extraido.xlsx", index=False)

print(
    f"Sucesso! {len(lista_produtos)} produtos coletados para"
    " Catalogo_Extraido.xlsx"
)