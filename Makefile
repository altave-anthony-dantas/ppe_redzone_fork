.PHONY: test format lint install

test:
	@uv run --no-project pytest tests --cov-report html --cov=sauron_forkliftpperedzone/ tests/ --cov-fail-under=80

lint:
	@uv run --no-project ruff check sauron_forkliftpperedzone/ tests/ --fix
	@uv run --no-project mypy sauron_forkliftpperedzone/

format:
	@uv run --no-project ruff format sauron_forkliftpperedzone/ tests/

install:
	@uv sync --locked
	@uv run pre-commit install
	@uv run pre-commit install --hook-type commit-msg
