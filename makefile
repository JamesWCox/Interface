#!/bin/bash 

check: check_python
	@echo -e Executing test suite 

# https://docs.pytest.org/en/6.2.x/usage.html#cmdline
check_python:
	@echo -e Executing python test suite 
	python3 -m pytest test/
	@echo -e Executed python test suite 
