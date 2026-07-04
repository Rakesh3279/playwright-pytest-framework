.PHONY: install browsers test test-smoke test-regression test-ui test-api test-visual test-a11y test-mocked update-snapshots report clean

install:
	pip install -r requirements.txt

browsers:
	playwright install --with-deps chromium

test:
	pytest

test-smoke:
	pytest -m smoke

test-regression:
	pytest -m regression

test-ui:
	pytest -m ui

test-api:
	pytest -m api

test-visual:
	pytest -m visual

test-a11y:
	pytest -m a11y

test-mocked:
	pytest tests/api/test_mocked_api.py tests/ui/test_ui_with_mocked_api.py

update-snapshots:
	pytest -m visual --update-snapshots

parallel:
	pytest -n auto

report:
	open reports/report.html || xdg-open reports/report.html

clean:
	rm -rf reports/ .pytest_cache/ __pycache__ **/__pycache__ test-results/
