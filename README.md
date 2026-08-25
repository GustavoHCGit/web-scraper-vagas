# Web Scraper de Vagas






[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)


[![Requests](https://img.shields.io/badge/HTTP-Requests-2CA5E0)](https://requests.readthedocs.io/)


[![Status](https://img.shields.io/badge/status-estudo%20e%20portfólio-2ea44f)](#)






Script em Python para recolher informações de vagas de emprego, filtrar resultados por termo de busca e exportar os dados estruturados para CSV. O projecto combina `requests`, `BeautifulSoup` e `pandas` num fluxo simples, reproduzível e fácil de adaptar a diferentes páginas de vagas.






## Demonstração






A demonstração abaixo mostra a execução do script no terminal e o fluxo de exportação dos resultados:






![Demonstração do Web Scraper](demo-terminal.svg)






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
