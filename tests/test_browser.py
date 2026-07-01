from utils.config import BASE_URL


def test_browser_launch(page):

    page.goto(BASE_URL)

    assert "Swag Labs" in page.title()