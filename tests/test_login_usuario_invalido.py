import allure
from pages.login_page import LoginPage
from utils.env_loader import get_env_variable


@allure.epic("ServeRest")
@allure.feature("Login")
@allure.story("Login com credenciais inválidas")
@allure.title("Validar mensagem de erro para login inválido")
def test_login_usuario_invalido(page, logger):
    email = get_env_variable("LOGIN_EMAIL")
    senha = get_env_variable("LOGIN_PASSWORD")

    login_page = LoginPage(page)

    with allure.step("Acessar página de login"):
        logger.info("Acessando página de login")
        login_page.acessar_pagina()

    with allure.step("Preencher credenciais inválidas e clicar em entrar"):
        logger.info(f"Preenchendo email: {email}")
        logger.info("Preenchendo senha inválida")
        login_page.realizar_login(email, senha)

    with allure.step("Validar exibição da mensagem de erro"):
        mensagem_visivel = login_page.mensagem_login_invalido_visivel()
        logger.info(f"Mensagem 'Email e/ou senha inválidos' visível? {mensagem_visivel}")

        assert mensagem_visivel, "A mensagem 'Email e/ou senha inválidos' não foi exibida."