.PHONY: help install install-dev lint format test clean notebooks setup

help:
	@echo "Available commands:"
	@echo "  make install       Install production dependencies"
	@echo "  make install-dev   Install development dependencies"
	@echo "  make lint          Run ruff linter"
	@echo "  make format        Format code with black + isort"
	@echo "  make test          Run pytest with coverage"
	@echo "  make clean         Remove caches and temporary files"
	@echo "  make setup         Full project setup (install + create dirs)"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install -e ".[dev]"

lint:
	ruff check src tests
	mypy src

format:
	isort src tests
	black src tests

test:
	pytest tests/ -v --cov=src --cov-report=term-missing

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf .coverage htmlcov/ dist/ build/ *.egg-info

setup: install-dev
	@echo "Project setup completed successfully."
