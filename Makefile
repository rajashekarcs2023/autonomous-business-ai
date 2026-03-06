.PHONY: install test seller buyer setup discover lint clean

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ -v

seller:
	python seller.py

buyer:
	python buyer.py

setup:
	python setup.py

discover:
	python discover.py

lint:
	python -m flake8 *.py utils/ --max-line-length=120

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

status:
	python status.py

cli:
	python cli.py
