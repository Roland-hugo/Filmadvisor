###### TEST ######

.PHONY: test
test:
	poetry run pytest tests --cov-config=pyproject.toml --cov --cov-report=term-missing

###### SAFETY ######

.PHONY: bandit
bandit:
	poetry run bandit

.PHONY: pip-audit
pip-audit:
	poetry run pip-audit --skip-editable

###### FORMATTING ######

.PHONY: ruff
ruff:
	poetry run ruff check --fix

.PHONY: fmt
fmt:
	poetry run ruff format

.PHONY: pre-commit
pre-commit:
	poetry run pre-commit run --all-files

###### TYPING ######

.PHONY: mypy
mypy:
	MYPYPATH=src poetry run mypy --explicit-package-bases .

###### ALL CHECKS ######

.PHONY: checks
checks: bandit pip-audit ruff mypy test
