# Web Scraper de Vagas



[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)

[![Requests](https://img.shields.io/badge/HTTP-Requests-2CA5E0)](https://requests.readthedocs.io/)

[![Status](https://img.shields.io/badge/status-estudo%20e%20portfólio-2ea44f)](#)



Script em Python para recolher informações de vagas de emprego, filtrar resultados por termo de busca e exportar os dados estruturados para CSV. O projecto combina `requests`, `BeautifulSoup` e `pandas` num fluxo simples, reproduzível e fácil de adaptar a diferentes páginas de vagas.



## Demonstração



A demonstração abaixo mostra a execução do script no terminal e o fluxo de exportação dos resultados:



![Demonstração do Web Scraper](assets/demo-terminal.svg)



## Funcionalidades



- Faz requisições HTTP para uma página de vagas.
- 
- Extrai título, empresa, localização e link das oportunidades.
- 
- Filtra resultados por termo de busca.
- 
- Organiza os dados num `DataFrame` do pandas.
- 
- Exporta os resultados para um ficheiro CSV.
- 
- Permite adaptar a URL e os seletores CSS ao site pretendido.
- 


## Tecnologias



| Tecnologia | Utilização |

| --- | --- |

| Python | Linguagem principal do projecto |

| Requests | Requisições HTTP |

| BeautifulSoup4 | Leitura e parsing do HTML |

| Pandas | Estruturação e exportação dos dados |



## Como executar



### 1. Clonar o repositório



```bash

git clone https://github.com/GustavoHCGit/web-scraper-vagas.git

cd web-scraper-vagas

```



### 2. Criar o ambiente e instalar dependências



```bash

python -m venv venv

# Linux/macOS

source venv/bin/activate

# Windows PowerShell: .\venv\Scripts\Activate.ps1



pip install -r requirements.txt

```



### 3. Executar



```bash

python main.py

```



O ficheiro `main.py` contém um exemplo de utilização. Para um cenário real, ajuste a URL, o termo de busca e os seletores CSS (`job-listing`, `job-title`, `company-name`, `location` e `job-link`) de acordo com a estrutura do site escolhido.



## Exemplo de resultado



```text

Título                  Empresa              Localização       Link

Python Developer        Empresa Exemplo      São Paulo         https://exemplo.com/vaga

Data Analyst            Empresa Exemplo      Remoto            https://exemplo.com/vaga



Resultados guardados em vagas.csv

```



## Estrutura do projecto



```text

.

├── main.py

├── requirements.txt

└── README.md

```



## Aviso de utilização



Utilize o scraper apenas em páginas cujo acesso automatizado seja permitido. Respeite os termos de utilização, o `robots.txt` e os limites de requisições do site consultado.



## Licença



Este projecto está disponível para fins de estudo e portfólio.





