.PHONY: help install run test clean lint format venv

help:
	@echo "RAG Application - Available Commands"
	@echo "===================================="
	@echo "make venv           - Create virtual environment"
	@echo "make install        - Install dependencies"
	@echo "make run            - Run the RAG application"
	@echo "make notebook       - Run Jupyter notebook"
	@echo "make test           - Run test suite"
	@echo "make lint           - Run linting checks"
	@echo "make format         - Format code with black"
	@echo "make clean          - Clean cache and temporary files"
	@echo "make all            - Install and run"

venv:
	python -m venv rag
	@echo "Virtual environment created. Activate with: rag\Scripts\Activate.ps1"

install:
	pip install -r requirements.txt

run:
	python main.py

notebook:
	jupyter notebook rag-app-local.ipynb

test:
	pytest tests/ -v

lint:
	pylint src/ main.py

format:
	black src/ main.py tests/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

download-pdfs:
	python -c "from src.data_loader import CensusDataLoader; loader = CensusDataLoader(); loader.download_pdfs()"

all: install run
