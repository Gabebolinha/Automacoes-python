import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv

url = "https://quotes.toscrape.com"

with open("frases.csv", "w", newline="", encoding="utf-8-sig") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")
    escritor.writerow(["autor", "frase", "tags"])            # títulos, uma vez só

    while url:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        soup = BeautifulSoup(resposta.text, "html.parser")

        for bloco in soup.select("div.quote"):
            frase = bloco.select_one("span.text").get_text()
            autor = bloco.select_one("small.author").get_text()
            tags = [link.get_text() for link in bloco.select("a.tag")]
            escritor.writerow([autor, frase, ", ".join(tags)])   # os dados

        botao = soup.select_one("li.next a")

        if botao:
            url = urljoin(url, botao["href"])
        else:
            url = None

print("Pronto!")