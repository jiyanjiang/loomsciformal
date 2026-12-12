PYTHON ?= .venv/bin/python

.PHONY: venv test run

venv:
	./bootstrap.sh

test: venv
	PYTHONPATH=. $(PYTHON) -m unittest discover -s tests -p 'test_*.py' -v

run: venv
	PYTHONPATH=. $(PYTHON) -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json
