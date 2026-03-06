import allure
from pages.cadastro_usuario_page import CadastroUsuarioPage


@allure.epic("ServeRest")
@allure.feature("Cadastro de Usuário")
@allure.story("Cadastrar usuário administrador")
@allure.title("Cadastro Usuário Administrador")
def test_cadastro_usuario_administrador(page, logger):
    nome = "Gabriel"
    email = "gabriel.vinicius@gmail.com"
    senha = "080317"

    cadastro_page = CadastroUsuarioPage(page)

    with allure.step("Acessar página de cadastro"):
        logger.info("Acessando página de cadastro de usuário administrador")
        cadastro_page.acessar_pagina()

    with allure.step("Preencher formulário e marcar flag de administrador"):
        logger.info(f"Preenchendo nome: {nome}")
        logger.info(f"Preenchendo email: {email}")
        logger.info("Preenchendo senha")
        logger.info("Marcando checkbox de administrador")

        cadastro_page.cadastrar_usuario(
            nome=nome,
            email=email,
            senha=senha,
            administrador=True
        )

    with allure.step("Validar resultado esperado"):
        sucesso = cadastro_page.cadastro_foi_sucesso()
        email_em_uso = cadastro_page.email_ja_em_uso()
        url_atual = cadastro_page.obter_url_atual()

        logger.info(f"URL atual: {url_atual}")
        logger.info(f"Sucesso: {sucesso}")
        logger.info(f"Email já em uso: {email_em_uso}")

        assert sucesso or email_em_uso, (
            "Resultado inesperado: não redirecionou para /admin/home "
            "e não exibiu a mensagem de e-mail já cadastrado."
        )

        if sucesso:
            assert "/admin/home" in url_atual
            logger.info("Cadastro de usuário administrador realizado com sucesso.")
        else:
            logger.info("O sistema informou que o e-mail do administrador já está em uso.")