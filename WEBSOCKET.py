import asyncio
import websockets

async def main():
    async with websockets.connect("wss://echo.websocket.org") as ws:
        print("Servidor:", await ws.recv())        # boas-vindas

        while True:
            texto = input("Você: ")                # 1. lê
            if texto == "sair":                    # 2. quer sair?
                break

            await ws.send(texto)                   # 3. envia
            resposta = await ws.recv()             # 4. recebe
            print("Voltou:", resposta)

            if "oi" in resposta.lower():           # 5. reage
                print("Bot: oi! Tudo certo?")

asyncio.run(main())