import pytest

from pages.wikipedia_page import WikipediaPage


@pytest.mark.smoke
def test_prueba_cola_nodos_01_12(driver):
    pagina = WikipediaPage(driver)
    pagina.abrir_url("https://es.wikipedia.org/wiki/Chile")
    pagina.ir_a_republica()
    pagina.abrir_url("https://es.wikipedia.org/wiki/Rep%C3%BAblica")
    pagina.ir_a_desambiguacion()
    pagina.abrir_url(
        "https://es.wikipedia.org/wiki/Rep%C3%BAblica_(desambiguaci%C3%B3n)"
    )
    pagina.ir_a_republica_parlamentaria()
    pagina.abrir_url("https://es.wikipedia.org/wiki/Rep%C3%BAblica_parlamentaria")

    assert pagina.titulo_articulo() == "República parlamentaria"