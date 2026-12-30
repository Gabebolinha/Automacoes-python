# Automação com Python

Estudos e scripts práticos de web scraping, automação de navegador, WebSocket, alertas, consolidação de dados e visualização.

## Projetos
- **Scraper:** coleta frases de várias páginas e salva em CSV ou Excel.
- **Coletor de livros (`selenium/coletor_livros.py`):** usa Selenium para entrar na categoria Mystery do Books to Scrape, percorre as páginas, filtra com `pandas` os livros abaixo de £30 e gera `livros_baratos.xlsx`.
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

# Coletor de livros (usa o navegador Brave)
python selenium\coletor_livros.py

# Monitor de criptomoedas
python websocket\monitor.py

# Comparador de moedas
python comparador.py

# Consolidador de planilhas
python planilhas\juntar.py
```