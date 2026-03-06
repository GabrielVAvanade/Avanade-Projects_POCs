# ServeRest UI Automation - Playwright + Python

Projeto de automação de testes UI utilizando **Playwright**, **Python**, **Pytest**, **Page Object Model (POM)** e **Allure Report**.

## Objetivo do projeto

Automatizar fluxos da aplicação ServeRest Web, cobrindo cenários como:

- cadastro de usuário comum
- cadastro de usuário administrador
- login inválido
- validações de sucesso e mensagens de erro
- geração de evidências com screenshot, vídeo e relatório Allure

---

## Tecnologias utilizadas

- Python
- Playwright
- Pytest
- Pytest Playwright
- Allure Pytest
- Python Dotenv

---

## Estrutura do projeto

```text
serverest
│   README.md
│   requirements.txt
│   pytest.ini
│   .env
│   .env.example
│
├── pages
│   ├── __init__.py
│   ├── cadastro_usuario_page.py
│   └── login_page.py
│
├── tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_cadastro_usuario.py
│   ├── test_cadastro_usuario_administrador.py
│   └── test_login_usuario_invalido.py
│
├── utils
│   ├── __init__.py
│   ├── env_loader.py
│   └── logger.py
│
├── logs
├── screenshots
├── test-results
└── allure-results

Padrão de automação adotado

O projeto segue o padrão Page Object Model (POM).

Como funciona a lógica

Os elementos e ações de cada tela ficam centralizados na pasta pages

Os cenários de teste ficam na pasta tests

Utilitários como logger e leitura do .env ficam na pasta utils

O conftest.py centraliza:

logger

geração automática do .env a partir do .env.example

captura de screenshots

anexação de vídeos no Allure

controle de status do teste

Configuração do ambiente
1. Clonar ou baixar o projeto
git clone <URL_DO_REPOSITORIO>
cd serverest
2. Instalar dependências
python -m pip install -r requirements.txt
3. Instalar os navegadores do Playwright
python -m playwright install
Variáveis de ambiente

O projeto utiliza um arquivo .env para armazenar credenciais e dados sensíveis.

Exemplo de .env.example
LOGIN_EMAIL=your_email_here
LOGIN_PASSWORD=your_password_here
Criação automática do .env

Caso o arquivo .env não exista, o projeto cria automaticamente uma cópia de .env.example durante a execução dos testes.
Como executar os testes
Executar todos os testes
python -m pytest
Executar um teste específico
python -m pytest tests/test_login_usuario_invalido.py -v
Executar testes filtrando por nome
python -m pytest -k login -v
Relatório Allure

Após a execução dos testes, os resultados ficam na pasta:
allure-results
Abrir o relatório Allure
allure serve allure-results
Exemplo no Git Bash com caminho completo do Allure
"/c/Users/gabriel.v.alves/tools/allure/allure-2.37.0/bin/allure.bat" serve allure-results
Evidências geradas

Durante a execução, o projeto gera:

logs em arquivo

screenshots

vídeos

relatório Allure

Pastas de evidências

logs/

screenshots/

test-results/

allure-results/

Cenários automatizados
Cadastro de usuário comum

Acessa a página de cadastro, preenche nome, e-mail e senha, e valida:

redirecionamento para /admin/home

ou mensagem Este email já está sendo usado

Cadastro de usuário administrador

Acessa a página de cadastro, preenche os dados, marca o checkbox de administrador e valida:

redirecionamento para /admin/home

ou mensagem Este email já está sendo usado

Login inválido

Acessa a página de login, informa credenciais inválidas e valida a mensagem:

Email e/ou senha inválidos

Boas práticas adotadas

uso de Page Object Model

uso de .env para dados sensíveis

uso de .env.example para facilitar setup

logs e evidências automáticas

testes com steps no Allure

separação entre páginas, testes e utilitários

Observações

O arquivo .env não deve ser versionado

O arquivo .env.example deve ser mantido no repositório

O Allure CLI precisa estar instalado na máquina para abertura do relatório

O projeto foi configurado para execução local via Git Bash no Windows

Autor

Gabriel Alves

