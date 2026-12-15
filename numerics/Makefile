PYTHON ?= .venv/bin/python

.PHONY: venv test run run-dmrg run-llg run-co run-spin run-fock run-ssh-lab run-dice-magnon run-pxp-floquet run-spin1-kitaev

venv:
	./bootstrap.sh

test: venv
	PYTHONPATH=. $(PYTHON) -m unittest discover -s tests -p 'test_*.py' -v

run: venv
	PYTHONPATH=. $(PYTHON) -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json

run-dmrg: venv
	PYTHONPATH=. $(PYTHON) -m heisenberg_dmrg.run --config heisenberg_dmrg/configs/heisenberg_dmrg.json

run-llg: venv
	PYTHONPATH=. $(PYTHON) -m llg_domain_wall.run --config llg_domain_wall/configs/llg_domain_wall.json

run-co: venv
	PYTHONPATH=. $(PYTHON) -m co_domain_wall.run --config co_domain_wall/configs/co_domain_wall.json

run-spin: venv
	PYTHONPATH=. $(PYTHON) -m spin_finite.ed

run-fock: venv
	PYTHONPATH=. $(PYTHON) -m fock_space.car

run-ssh-lab: venv
	PYTHONPATH=. $(PYTHON) -m ssh_chain_lab.spectrum

run-dice-magnon: venv
	PYTHONPATH=. $(PYTHON) -m dice_magnon.run --config dice_magnon/configs/dice_magnon.json

run-pxp-floquet: venv
	PYTHONPATH=. $(PYTHON) -m pxp_floquet.run --config pxp_floquet/configs/pxp_floquet.json

run-spin1-kitaev: venv
	PYTHONPATH=. $(PYTHON) -m spin1_kitaev.run --config spin1_kitaev/configs/spin1_kitaev.json
