PYTHON = .venv/bin/python
PIP = .venv/bin/pip
RUFF = .venv/bin/python -m ruff
PRE_COMMIT = .venv/bin/pre-commit
PYTEST_PROCCESS_COUNT = 4

.PHONY : venv, install, clean, format, lint, migrate, test, run

venv :
	python3 -m venv .venv
	$(PIP) install --upgrade pip
	$(MAKE) install

install :
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	$(PRE_COMMIT) install

clean :
	sudo find . -name '*.pyc' -exec rm {} +
	sudo find . -name '*.pyo' -exec rm {} +
	sudo find . -name '*~' -exec rm {} +
	sudo find . -name '__pycache__' -exec rm -fr {} +
	sudo rm -fr src/.ipython

setup :
	$(MAKE) clean
	$(MAKE) venv
	$(MAKE) install

format :
	$(RUFF) format .

lint :
	$(RUFF) lint .

migrate :
	$(PYTHON) manage.py makemigrations
	$(PYTHON) manage.py migrate

run :
	$(PYTHON) manage.py runserver 0.0.0.0:9123

unit-test :
	pytest -n $(PYTEST_PROCCESS_COUNT) --cov=api test/unit --cov-report term-missing
.PHONY : unit-test

integration-test :
	pytest -n $(PYTEST_PROCCESS_COUNT) --cov=api test/integration --cov-report term-missing
.PHONY : integration-test
