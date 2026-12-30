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
navegador.get("https://quotes.toscrape.com/js/")

dados = []

while True:
    # 1. Coleta todas as citações da página atual
    for bloco in navegador.find_elements(By.CLASS_NAME, "quote"):
        dados.append({
            "frase": bloco.find_element(By.CLASS_NAME, "text").text,
            "autor": bloco.find_element(By.CLASS_NAME, "author").text,
        })

    # 2. Procura o botão "Next →" na página atual
    botoes_next = navegador.find_elements(By.CSS_SELECTOR, "li.next a")
    if not botoes_next:
        break  # Sai do loop na última página

    # 3. Clica para ir para a próxima página
    botoes_next[0].click()

navegador.quit()

df = pd.DataFrame(dados)
print(df["autor"].value_counts())
df.drop_duplicates(subset="frase")
df["autor"].value_counts().head(5)
df[df["autor"] == "Albert Einstein"]
df.to_excel("citacoes.xlsx", index=False)
df.to_csv("arquivo.csv", index=False)


contagem_autores = df["autor"].value_counts()
autor_top = contagem_autores.index[0]
frases_einstein = df[df["autor"] == "Albert Einstein"]
print(frases_einstein)