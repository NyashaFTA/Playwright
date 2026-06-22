import pytest
from playwright.sync_api import APIRequestContext, Playwright
from config.settings import BASE_URL, API_URL


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "base_url": BASE_URL,
    }


@pytest.fixture(scope="session")
def api_request_context(playwright: Playwright):
    context: APIRequestContext = playwright.request.new_context(base_url=API_URL)
    yield context
    context.dispose()
