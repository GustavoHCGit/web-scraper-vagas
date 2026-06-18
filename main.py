import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_vagas(url, termo_busca):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    vagas = []
    # Exemplo: Adaptar seletores CSS para o site alvo
    # Este é um exemplo genérico, precisaria ser ajustado para um site real de vagas
    for vaga_div in soup.find_all('div', class_='job-listing'): # Substituir 'job-listing' pelo seletor real
        titulo = vaga_div.find('h2', class_='job-title').text.strip() if vaga_div.find('h2', class_='job-title') else 'N/A'
        empresa = vaga_div.find('span', class_='company-name').text.strip() if vaga_div.find('span', class_='company-name') else 'N/A'
        localizacao = vaga_div.find('span', class_='location').text.strip() if vaga_div.find('span', class_='location') else 'N/A'
        link = vaga_div.find('a', class_='job-link')['href'] if vaga_div.find('a', class_='job-link') else 'N/A'

        if termo_busca.lower() in titulo.lower() or termo_busca.lower() in empresa.lower():
            vagas.append({
                'Titulo': titulo,
                'Empresa': empresa,
                'Localizacao': localizacao,
                'Link': link
            })
    return pd.DataFrame(vagas)

if __name__ == "__main__":
    # Exemplo de uso (URL e termo de busca fictícios)
    # Em um cenário real, você precisaria de URLs de sites de vagas específicos
    url_exemplo = "https://www.example.com/jobs" # Substituir por uma URL real
    termo = "Python"

    print(f"Buscando vagas de '{termo}' em {url_exemplo}...")
    df_vagas = scrape_vagas(url_exemplo, termo)

    if not df_vagas.empty:
        print("Vagas encontradas:")
        print(df_vagas.to_markdown(index=False))
        df_vagas.to_csv(f"vagas_{termo}.csv", index=False)
        print(f"Dados salvos em vagas_{termo}.csv")
    else:
        print("Nenhuma vaga encontrada para o termo especificado.")
