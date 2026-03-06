from playwright.sync_api import Page, expect


class LoginPage:
    URL = "https://front.serverest.dev/login"

    def __init__(self, page: Page):
        self.page = page
        self.input_email = page.locator('[data-testid="email"]')
        self.input_senha = page.locator('[data-testid="senha"]')
        self.botao_entrar = page.locator('[data-testid="entrar"]')
        self.mensagem_login_invalido = page.locator("span", has_text="Email e/ou senha inválidos")

    def acessar_pagina(self):
        self.page.goto(self.URL)
        expect(self.input_email).to_be_visible()

    def preencher_email(self, email: str):
        self.input_email.fill(email)

    def preencher_senha(self, senha: str):
        self.input_senha.fill(senha)

    def clicar_entrar(self):
        self.botao_entrar.click()

    def realizar_login(self, email: str, senha: str):
        self.preencher_email(email)
        self.preencher_senha(senha)
        self.clicar_entrar()

    def mensagem_login_invalido_visivel(self) -> bool:
        expect(self.mensagem_login_invalido).to_be_visible()
        return self.mensagem_login_invalido.is_visible()