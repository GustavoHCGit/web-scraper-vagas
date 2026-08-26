import pandas as pd
import requests

from main import scrape_vagas


def test_scrape_vagas_filters_and_extracts(monkeypatch):
    html = """
    <div class="job-listing">
      <h2 class="job-title">Python Developer</h2>
      <span class="company-name">Acme</span>
      <span class="location">Remote</span>
      <a class="job-link" href="https://example.test/python">Apply</a>
    </div>
    <div class="job-listing">
      <h2 class="job-title">Designer</h2>
      <span class="company-name">Studio</span>
      <span class="location">Lisbon</span>
      <a class="job-link" href="https://example.test/design">Apply</a>
    </div>
    """

    class Response:
        content = html.encode()

    monkeypatch.setattr(requests, "get", lambda url, timeout: Response())

    result = scrape_vagas("https://example.test/jobs", "python")

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 1
    assert result.iloc[0].to_dict() == {
        "Titulo": "Python Developer",
        "Empresa": "Acme",
        "Localizacao": "Remote",
        "Link": "https://example.test/python",
    }
