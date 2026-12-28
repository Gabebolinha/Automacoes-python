import asyncio
import csv
import json
from datetime import datetime

import websockets
from plyer import notification

MOEDAS = ["btcusdt", "ethusdt", "solusdt"]
LIMITE = 0.05                                   # em %

canais = "/".join(f"{m}@trade" for m in MOEDAS)
URL = f"wss://data-stream.binance.vision/stream?streams={canais}"

referencias = {}                                # moeda -> preço de referência
contagem = {}                                   # moeda -> quantos alertas


def salvar(moeda, preco, variacao):
    try:
        with open("alertas_moedas.csv", "a", newline="", encoding="utf-8-sig") as arquivo:
            hora = datetime.now().strftime("%d/%m %H:%M:%S")
            csv.writer(arquivo, delimiter=";").writerow([hora, moeda, preco, f"{variacao:+.2f}%"])
    except PermissionError:
        print("Não salvei: fecha o CSV no Excel.")


def analisar(moeda, preco):
    if moeda not in referencias:                # primeira vez dessa moeda
        referencias[moeda] = preco
        print(f"{moeda}: começando em US$ {preco:,.2f}")
        return

    variacao = (preco - referencias[moeda]) / referencias[moeda] * 100

    if abs(variacao) >= LIMITE:
        texto = f"{moeda}: US$ {preco:,.2f} ({variacao:+.2f}%)"
        print(texto)
        salvar(moeda, preco, variacao)
        notification.notify(title="Alerta de preço", message=texto, timeout=5)
        referencias[moeda] = preco
        contagem[moeda] = contagem.get(moeda, 0) + 1


async def main():
    async for ws in websockets.connect(URL):
        try:
            async for mensagem in ws:
                dados = json.loads(mensagem)["data"]
                analisar(dados["s"], float(dados["p"]))
        except websockets.ConnectionClosed:
            print("Conexão caiu, reconectando...")


try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("\n--- Resumo ---")
    for moeda, total in contagem.items():
        print(f"{moeda}: {total} alerta(s)")