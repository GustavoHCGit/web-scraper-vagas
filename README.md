# Web Scraper de Vagas

Um script Python para realizar web scraping de vagas de emprego em sites, utilizando `requests` para fazer as requisições HTTP e `BeautifulSoup` para parsear o HTML. Os dados extraídos são organizados em um DataFrame Pandas e podem ser salvos em um arquivo CSV.

## Tecnologias Utilizadas

*   **Python**: Linguagem de programação principal.
*   **Requests**: Biblioteca para fazer requisições HTTP a páginas web.
*   **BeautifulSoup4**: Biblioteca para parsear HTML e XML, facilitando a extração de dados.
*   **Pandas**: Biblioteca para manipulação e análise de dados, utilizada para estruturar as vagas encontradas em um DataFrame.

## Funcionalidades

*   Realiza requisições HTTP para uma URL específica.
*   Extrai informações de vagas (título, empresa, localização, link) de uma página HTML.
*   Filtra vagas com base em um termo de busca.
*   Organiza os dados extraídos em um DataFrame Pandas.
*   Salva os resultados em um arquivo CSV.

## Como Executar o Projeto

Siga os passos abaixo para configurar e executar o web scraper localmente:

1.  **Clone o repositório** (se ainda não o fez):

    ```bash
    git clone <URL_DO_REPOSITORIO>
    cd web_scraper_vagas
    ```

2.  **Crie e ative um ambiente virtual** (recomendado):

    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: .\venv\Scripts\activate
    ```

3.  **Instale as dependências**:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o script**:

    ```bash
    python main.py
    ```

    **Nota**: O script `main.py` contém um exemplo de uso com uma URL e termo de busca fictícios. Para utilizá-lo em um cenário real, você precisará **adaptar a URL e os seletores CSS** (`job-listing`, `job-title`, `company-name`, `location`, `job-link`) para o site de vagas que deseja raspar.
