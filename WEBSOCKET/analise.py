import pandas as pd
import matplotlib.pyplot as plt

# 1. lê o CSV
df = pd.read_csv("alertas_moedas.csv", sep=";", encoding="utf-8-sig",
                 names=["hora", "moeda", "preco", "variacao"])

# 2. transforma o texto da hora em data de verdade
df["hora"] = pd.to_datetime(df["hora"], format="%d/%m %H:%M:%S")

# 3. conta quantos alertas cada moeda teve
print(df["moeda"].value_counts())

# 4. filtra só o Bitcoin e desenha
btc = df[df["moeda"] == "BTCUSDT"]

plt.plot(btc["hora"], btc["preco"], marker="o")
plt.title("Alertas do Bitcoin")
plt.xlabel("Horário")
plt.ylabel("Preço (US$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()