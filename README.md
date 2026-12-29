# Automação com Python

Estudos e scripts práticos de web scraping, WebSocket, alertas, consolidação de dados e visualização.

## Projetos
- **Scraper:** coleta frases de várias páginas e salva em CSV ou Excel.
- **Monitor de preços:** acompanha criptomoedas em tempo real via WebSocket, com alerta no Windows, salvamento de histórico e mensagens no Telegram.
- **Comparador de moedas:** lê `alertas_moedas.csv`, ordena por horário, normaliza a variação percentual desde o primeiro alerta com `pandas` e gera o gráfico comparativo com `matplotlib`.
- **Consolidador de planilhas (`planilhas/juntar.py`):** junta arquivos `.xlsx` e `.csv` da pasta `entrada/`, normaliza `data` e `valor`, ordena e gera `total.xlsx` formatado com `openpyxl`.

## Configuração
Crie um arquivo `.env` na raiz (a partir do `.env.example`) com as variáveis exigidas pelo monitor (ex.: token do bot e `chat_id` do Telegram).

## Como rodar
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Monitor de criptomoedas
python websocket\monitor.py

# Comparador de moedas
python comparador.py

# Consolidador de planilhas
python planilhas\juntar.py