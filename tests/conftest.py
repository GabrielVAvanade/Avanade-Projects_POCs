import os
import shutil
from pathlib import Path

import allure
import pytest

from utils.logger import get_logger

# Cria o .env automaticamente caso não exista
if not os.path.exists(".env") and os.path.exists(".env.example"):
    shutil.copy(".env.example", ".env")


@pytest.fixture(scope="session")
def logger():
    return get_logger("serverest-tests")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True)
def evidencias(page, request, logger):
    logger.info(f"Iniciando teste: {request.node.name}")
    yield

    test_name = request.node.name
    os.makedirs("screenshots", exist_ok=True)

    screenshot_path = f"screenshots/{test_name}.png"
    page.screenshot(path=screenshot_path, full_page=True)
    logger.info(f"Screenshot salva em: {screenshot_path}")

    with open(screenshot_path, "rb") as image_file:
        allure.attach(
            image_file.read(),
            name=f"{test_name}_screenshot_final",
            attachment_type=allure.attachment_type.PNG
        )

    try:
        if page.video:
            video_path = page.video.path()
            if video_path and Path(video_path).exists():
                logger.info(f"Vídeo salvo em: {video_path}")
                with open(video_path, "rb") as video_file:
                    allure.attach(
                        video_file.read(),
                        name=f"{test_name}_video",
                        attachment_type=allure.attachment_type.WEBM
                    )
    except Exception as e:
        logger.warning(f"Não foi possível anexar vídeo ao Allure: {e}")

    if hasattr(request.node, "rep_call"):
        if request.node.rep_call.passed:
            logger.info(f"Teste PASSOU: {test_name}")
        elif request.node.rep_call.failed:
            logger.error(f"Teste FALHOU: {test_name}")