import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

# antes do while cria a planilha e o cabeçalho
planilha = Workbook()
aba = planilha.active
aba.append(["autor", "frase", "tags"])

url = "https://quotes.toscrape.com"

while url:
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    soup = BeautifulSoup(resposta.text, "html.parser")

    for bloco in soup.select("div.quote"):
        frase = bloco.select_one("span.text").get_text()
        autor = bloco.select_one("small.author").get_text()
        tags = [link.get_text() for link in bloco.select("a.tag")]
        aba.append([autor, frase, ", ".join(tags)])    # no lugar do writerow

    botao = soup.select_one("li.next a")

    if botao:
        url = urljoin(url, botao["href"])
    else:
        url = None

# depois do while arruma a aparência e salva
aba.column_dimensions["A"].width = 25
aba.column_dimensions["B"].width = 80
aba.column_dimensions["C"].width = 40

for celula in aba[1]:
    celula.font = Font(bold=True)                      # cabeçalho em negrito(fonte, basicamente)

for linha in aba.iter_rows():                          # passa por todas as linhas
    for celula in linha:
        celula.alignment = Alignment(wrap_text=True, vertical="top")

planilha.save("frases.xlsx")
print("Pronto!")