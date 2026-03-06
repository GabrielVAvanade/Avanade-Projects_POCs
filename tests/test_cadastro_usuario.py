import allure
from pages.cadastro_usuario_page import CadastroUsuarioPage


@allure.epic("ServeRest")
@allure.feature("Cadastro de Usuário")
@allure.story("Cadastrar usuário com e-mail informado")
@allure.title("Validar cadastro de usuário com sucesso ou e-mail já existente")
def test_cadastrar_usuario_com_email_fixo(page, logger):
    nome = "Gabriel"
    email = "gabriel.v.alves@avanade.com"
    senha = "080317"

    cadastro_page = CadastroUsuarioPage(page)

    with allure.step("Acessar página de cadastro"):
        logger.info("Acessando página")
        cadastro_page.acessar_pagina()

    with allure.step("Preencher formulário e submeter cadastro"):
        logger.info("Preenchendo cadastro")
        cadastro_page.cadastrar_usuario(nome, email, senha)

    with allure.step("Validar resultado esperado"):
        sucesso = cadastro_page.cadastro_foi_sucesso()
        email_em_uso = cadastro_page.email_ja_em_uso()

        logger.info(f"Sucesso: {sucesso}")
        logger.info(f"Email em uso: {email_em_uso}")

        assert sucesso or email_em_uso, (
            "Resultado inesperado: não redirecionou para /admin/home "
            "e não exibiu a mensagem de e-mail já cadastrado."
        )