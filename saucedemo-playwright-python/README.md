Install:
pip install -r requirements.txt
playwright install

Run tests:
pytest

Allure:
pytest --alluredir=allure-results
allure serve allure-results
