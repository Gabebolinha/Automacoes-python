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
navegador.get("https://the-internet.herokuapp.com/tables")

dados = []
for linha in navegador.find_elements(By.CSS_SELECTOR, "#table1 tbody tr"):
    colunas = linha.find_elements(By.TAG_NAME, "td")
    dados.append({
        "last name": colunas[0].text,
        "name": colunas[1].text,
        "email": colunas[2].text,
        "due": colunas[3].text,
    })
    navegador.quit()

df = pd.DataFrame(dados)
df["due"] = df["due"].str.replace("$", "", regex=False).astype(float)

print(df)