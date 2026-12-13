import pytest
from pathlib import Path
from selenium import webdriver
from utilities.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)
    logger.info("Started Chrome for %s", request.node.name)
    yield browser

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        Path("screenshots").mkdir(exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in request.node.name)
        browser.save_screenshot(f"screenshots/{safe_name}.png")
        logger.error("Test failed; screenshot saved for %s", request.node.name)

    browser.quit()
    logger.info("Closed Chrome for %s", request.node.name)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)
