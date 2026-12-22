.DEFAULT_GOAL := all
PYTHON ?= python
.PHONY: setup fetch import normalise validate classify lineage analyse build test all
setup:
	$(PYTHON) -m pip install -r requirements.txt
fetch:
	$(PYTHON) scripts/fetch_upstream.py
import normalise validate classify lineage:
	$(PYTHON) scripts/pipeline.py validate
analyse build:
	$(PYTHON) scripts/pipeline.py
test:
	$(PYTHON) -m unittest discover -s tests -v
all: build
	$(MAKE) test
