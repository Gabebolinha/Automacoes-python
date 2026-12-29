import asyncio
import csv
import json
import os
import threading
from datetime import datetime

import requests
import websockets
from dotenv import load_dotenv
from plyer import notification

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

MOEDAS = ["btcusdt", "ethusdt", "solusdt"]
LIMITE = 0.02                                    # em %

canais = "/".join(f"{m}@trade" for m in MOEDAS)
URL = f"wss://data-stream.binance.vision/stream?streams={canais}"

referencias = {}
contagem = {}


def enviar_telegram(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        resposta = requests.post(url, data={"chat_id": CHAT_ID, "text": texto}, timeout=10)
        if not resposta.ok:
            print("Telegram recusou:", resposta.status_code)
    except requests.RequestException:
        print("Não consegui falar com o Telegram.")


def salvar(moeda, preco, variacao):
    try:
        with open("alertas_moedas.csv", "a", newline="", encoding="utf-8-sig") as arquivo:
            hora = datetime.now().strftime("%d/%m %H:%M:%S")
            csv.writer(arquivo, delimiter=";").writerow([hora, moeda, preco, f"{variacao:+.2f}%"])
    except PermissionError:
        print("Não salvei: fecha o CSV no Excel.")


def avisar(texto):
    notification.notify(title="Alerta de preço", message=texto, timeout=5)
    enviar_telegram(texto)


def analisar(moeda, preco):
    if moeda not in referencias:
        referencias[moeda] = preco
        print(f"{moeda}: começando em US$ {preco:,.2f}")
        return

    variacao = (preco - referencias[moeda]) / referencias[moeda] * 100

    if abs(variacao) >= LIMITE:
        texto = f"{moeda}: US$ {preco:,.2f} ({variacao:+.2f}%)"
        print(texto)
        salvar(moeda, preco, variacao)
        threading.Thread(target=avisar, args=(texto,)).start()   # NOVO: avisa por fora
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


enviar_telegram("Monitor ligado!")

try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("\n--- Resumo ---")
    for moeda, total in contagem.items():
        print(f"{moeda}: {total} alerta(s)")