from playwright.sync_api import Page, expect


class CadastroUsuarioPage:
    URL = "https://front.serverest.dev/cadastrarusuarios"

    def __init__(self, page: Page):
        self.page = page
        self.input_nome = page.locator('[data-testid="nome"]')
        self.input_email = page.locator('[data-testid="email"]')
        self.input_password = page.locator('[data-testid="password"]')
        self.checkbox_administrador = page.locator('[data-testid="checkbox"]')
        self.botao_cadastrar = page.get_by_role("button", name="Cadastrar")
        self.mensagem_email_em_uso = page.locator("span", has_text="Este email já está sendo usado")

    def acessar_pagina(self):
        self.page.goto(self.URL)
        expect(self.input_nome).to_be_visible()

    def preencher_nome(self, nome: str):
        self.input_nome.fill(nome)

    def preencher_email(self, email: str):
        self.input_email.fill(email)

    def preencher_senha(self, senha: str):
        self.input_password.fill(senha)

    def marcar_administrador(self):
        self.checkbox_administrador.check()

    def desmarcar_administrador(self):
        self.checkbox_administrador.uncheck()

    def clicar_cadastrar(self):
        self.botao_cadastrar.click()

    def cadastrar_usuario(self, nome: str, email: str, senha: str, administrador: bool = False):
        self.preencher_nome(nome)
        self.preencher_email(email)
        self.preencher_senha(senha)

        if administrador:
            self.marcar_administrador()

        self.clicar_cadastrar()

    def cadastro_foi_sucesso(self) -> bool:
        self.page.wait_for_timeout(1500)
        return "/admin/home" in self.page.url

    def email_ja_em_uso(self) -> bool:
        self.page.wait_for_timeout(1500)
        return self.mensagem_email_em_uso.is_visible()

    def obter_url_atual(self) -> str:
        return self.page.url

    def administrador_esta_marcado(self) -> bool:
        return self.checkbox_administrador.is_checked()