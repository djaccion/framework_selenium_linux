from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class WikipediaPage(BasePage):
    ENLACE_REPUBLICANA = (By.LINK_TEXT, "republicana")
    ENLACE_DESAMBIGUACION = (By.LINK_TEXT, "República (desambiguación)")
    ENLACE_REPUBLICA_PARLAMENTARIA = (By.LINK_TEXT, "República parlamentaria")
    TITULO_ARTICULO = (By.ID, "firstHeading")

    def abrir_url(self, url):
        self.driver.get(url)
        return self

    def ir_a_republica(self):
        return self.hacer_clic(self.ENLACE_REPUBLICANA)

    def ir_a_desambiguacion(self):
        return self.hacer_clic(self.ENLACE_DESAMBIGUACION)

    def ir_a_republica_parlamentaria(self):
        return self.hacer_clic(self.ENLACE_REPUBLICA_PARLAMENTARIA)

    def titulo_articulo(self):
        self.esperar_texto(self.TITULO_ARTICULO, "República parlamentaria")
        return self.texto_de(self.TITULO_ARTICULO)
