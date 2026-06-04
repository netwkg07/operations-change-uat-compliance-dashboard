.PHONY: setup run validate test docker clean

setup:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -r dashboard/requirements.txt pytest

run:
	streamlit run dashboard/app.py

validate:
	python scripts/validate_data.py

test:
	pytest -q

docker:
	docker compose up --build

clean:
	rm -rf .pytest_cache **/__pycache__
