# 🕷️ Web Scraper de Produtos para Excel

Automação em Python que acessa páginas web, extrai automaticamente nomes de produtos, preços e status de estoque, e salva tudo estruturado em uma planilha Excel (`.xlsx`).

## 🚀 Problema resolvido
Substitui o monitoramento manual de preços e catálogos de concorrentes ou fornecedores na internet, gerando relatórios prontos para análise em segundos.

## 🛠️ Tecnologias utilizadas
- **Python 3**
- **Requests** (requisições HTTP para acessar páginas web)
- **BeautifulSoup4** (leitura e extração de dados estruturados do HTML)
- **Pandas & OpenPyXL** (organização dos dados e exportação para Excel)

## ▶️ Como usar
1. Instale as bibliotecas necessárias:
   ```bash
   pip install requests beautifulsoup4 pandas openpyxl
   ```
2. Execute o script:
   ```bash
   python coletor_dados.py
   ```
3. A planilha `Catalogo_Extraido.xlsx` será gerada na pasta do projeto.
