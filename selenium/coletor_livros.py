import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.binary_location = (
    r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
)

navegador = webdriver.Chrome(options=options)
navegador.implicitly_wait(3)
navegador.get("https://books.toscrape.com/")
navegador.find_element(By.LINK_TEXT, "Mystery").click()

dados = []

while True:
    # livros DESTA página
    livros = navegador.find_elements(By.CSS_SELECTOR, ".product_pod")

    for bloco in livros:
        dados.append({
            "titulo": bloco.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title"),
            "preco": bloco.find_element(By.CSS_SELECTOR, ".price_color").text,
            "disponibilidade": bloco.find_element(By.CSS_SELECTOR, ".instock").text
        })

    botoes_next = navegador.find_elements(By.CSS_SELECTOR, "li.next a")
    if not botoes_next:
        break  # última página

    botoes_next[0].click()

navegador.quit()
print(len(dados))  # 32

df = pd.DataFrame(dados)
print(len(dados))
print(df.columns)
df["preco"] = df["preco"].str.replace("£", "", regex=False).astype(float)

baratos = df[df["preco"] < 30]
baratos = baratos.sort_values("preco")
planilha = baratos.rename(columns={
    "titulo": "TÍTULO",
    "preco": "PREÇO (£)",
    "disponibilidade": "DISPONIBILIDADE"
})
planilha.to_excel("livros_baratos.xlsx", index=False)
print(baratos)