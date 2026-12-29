import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(
    "alertas_moedas.csv",
    sep=";",
    encoding="utf-8-sig",
    names=["hora", "moeda", "preco", "variacao"],
)

df["hora"] = pd.to_datetime(df["hora"], format="%d/%m %H:%M:%S", errors="coerce")
df["preco"] = (
    df["preco"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .pipe(pd.to_numeric, errors="coerce")
)

df = df.dropna(subset=["hora", "preco"]).sort_values("hora")

for moeda, grupo in df.groupby("moeda"):
    grupo = grupo.sort_values("hora")
    base = grupo["preco"].iloc[0]
    if base == 0:
        continue
    mudanca = (grupo["preco"] / base - 1) * 100
    plt.plot(grupo["hora"], mudanca, marker="o", label=moeda)

plt.title("Comparação das moedas")
plt.ylabel("Variação desde o primeiro alerta (%)")
plt.axhline(0, linestyle="--", linewidth=0.8)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()