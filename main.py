import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_vagas(url, termo_busca):
    response = requests.get(url, timeout=15)
    soup = BeautifulSoup(response.content, "html.parser")

    vagas = []
    for vaga_div in soup.find_all("div", class_="job-listing"):
        titulo_tag = vaga_div.find("h2", class_="job-title")
        empresa_tag = vaga_div.find("span", class_="company-name")
        localizacao_tag = vaga_div.find("span", class_="location")
        link_tag = vaga_div.find("a", class_="job-link")

        titulo = titulo_tag.get_text(strip=True) if titulo_tag else "N/A"
        empresa = empresa_tag.get_text(strip=True) if empresa_tag else "N/A"
        localizacao = localizacao_tag.get_text(strip=True) if localizacao_tag else "N/A"
        link = link_tag.get("href", "N/A") if link_tag else "N/A"

        termo = termo_busca.lower()
        if termo in titulo.lower() or termo in empresa.lower():
            vagas.append({
                "Titulo": titulo,
                "Empresa": empresa,
                "Localizacao": localizacao,
                "Link": link,
            })

    return pd.DataFrame(vagas)


if __name__ == "__main__":
    url_exemplo = "https://www.example.com/jobs"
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
