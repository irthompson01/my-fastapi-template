# This is a comment.
# You *must* indent using <TAB>s, not spaces.
# For the complete reference, please see https://www.gnu.org/software/make/manual/make.html
# Commands starting with "-" are ignoring their exit-code.
# If you're using GNU make and you need help debugging a makefile then there
# is a single line you should add. It's so useful that you should add it to
# every makefile you create.
# cfr. https://blog.jgc.org/2015/04/the-one-line-you-should-add-to-every.html
print-%: ; @echo $*=$($*)
# notdir: Extracts all but the directory-part of each filename.
# cfr https://www.gnu.org/software/make/manual/html_node/File-Name-Functions.html
ENV_NAME = $(notdir $(CURDIR))
ifeq ($(OS),Windows_NT)
    ACTIVATE = ".venv\Scripts\activate.bat"
    PIP_CONF = ".venv\pip.ini"
	CP = copy
else
    ACTIVATE = "source .venv/bin/activate"
    PIP_CONF = ".venv/pip.conf"
	CP = cp
endif

.ONESHELL:
.PHONY: help
help: # print out all possible make targets.
	@grep -E '^[a-zA-Z0-9 -]+:.*#' $(MAKEFILE_LIST) | sort | while read -r l; do printf "\033[1;32m$$(echo $$l | cut -f 1 -d':')\033[00m:$$(echo $$l | cut -f 2- -d'#')\n"; done

.PHONY: get-activate
get-activate: # echos (does not run) the command to activate the virtual environment
	@echo "Run this command in order to activate the virtual environment: "
	@echo $(ACTIVATE)

.PHONY: venv
venv: # Create the Python virtual environment
	python -m venv ./.venv
	$(CP) pip.conf $(PIP_CONF)
	
.PHONY: install
install: # install all dependencies
	pip install --upgrade pip
	pip install black flake8 httpx isort pytest pytest-cov requests_mock
	pip install -r requirements.txt

.PHONY: ssl
ssl: # create ssl certificates for local development
	mkcert -install
	mkdir -p ssl
	mkcert -cert-file ssl/cert.pem -key-file ssl/key.pem localhost 127.0.0.1 ::1

.PHONY: format
format: # apply black beautifier to codebase
	black .
	isort --tc --skip-gitignore --sg="^((?!py$$).)*$$)" --profile=black -w=88 -m=3 .

.PHONY: lint
lint: # apply linter to codebase
	flake8 --max-line-length=88 --select=C,E,F,W,B,B950 --ignore=W503,E402 --extend-ignore=E203,E501,W503 src test

.PHONY: start
start: # run the live server
	python app.py

.PHONY: run
run: # run the live server
	python app.py

.PHONY: docker
docker: # run the server as a docker container
	docker-compose up --build

.PHONY: test
test: # run the python unit and integration tests
	python -m pytest --cov=src --cov-fail-under=80 --cov-report html:test-report test

.PHONY: integration-test
integration-test: # run the python integration tests
	python -m pytest --cov=src --cov-report html:test-report test/integration

.PHONY: unit-test
unit-test: # run the python unit tests
	python -m pytest --cov=src --cov-fail-under=80 --cov-report html:test-report test/unit

.PHONY: semgrep
semgrep: # run semgrep static analysis
	semgrep --skip-unknown-extensions --config auto --config "p/python" --config "p/owasp-top-ten" --config "p/ci" --config "p/insecure-transport"

.PHONY: active-env-vars
active-env-vars: # print out all active environment variables
	grep -Rho --include="*.py" "Config\.[A-Za-z_][A-Za-z0-9_]*" src/ | sed 's/Config\.//' | sort -u