import asyncio
import json
import websockets
import csv
from datetime import datetime
from plyer import notification

URL = "wss://data-stream.binance.vision/ws/btcusdt@trade"
def salvar(preco, tipo):
    try:
        with open("alertas.csv", "a", newline="", encoding="utf-8-sig") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            hora = datetime.now().strftime("%d/%m %H:%M")
            escritor.writerow([hora, tipo, preco])
    except PermissionError:
        print("Não salvei: fecha o alertas.csv no Excel.")

def avisar(preco, tipo):
    notification.notify(
        title=f"Bitcoin {tipo}!",
        message=f"US$ {preco:,.2f}",
        timeout=5,                      # segundos na tela
    )

async def main():
    referencia = None

    async for ws in websockets.connect(URL):
        try:
            async for mensagem in ws:
                dados = json.loads(mensagem)
                preco = float(dados["p"])

                if referencia is None:
                    referencia = preco
                    print(f"Começando em US$ {preco:,.2f}")
                    continue

                diferenca = preco - referencia

                if abs(diferenca) >= 10:
                    if diferenca > 0:
                        print(f"SUBIU: US$ {preco:,.2f}")
                        salvar(preco, "subiu")
                        avisar(preco, "subiu")
                    else:
                        print(f"CAIU: US$ {preco:,.2f}")
                        salvar(preco, "caiu")
                        avisar(preco, "caiu")
                    referencia = preco

        except websockets.ConnectionClosed:
            print("Conexão caiu, reconectando...")
            continue
try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("Encerrado.")