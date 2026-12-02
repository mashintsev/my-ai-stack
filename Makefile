.PHONY: setup new catalog check

setup:
	git config core.hooksPath .githooks
	chmod +x .githooks/* scripts/*
	@[ -f .anonymize-denylist ] || cp .anonymize-denylist.example .anonymize-denylist
	@echo "Hooks enabled. Fill .anonymize-denylist with project/client names (never committed)."

new:
	@[ -n "$(CAT)" ] && [ -n "$(SLUG)" ] && [ -n "$(TITLE)" ] || { echo 'usage: make new CAT=<category> SLUG=<slug> TITLE="<title>"'; exit 2; }
	python3 scripts/new_solution.py "$(CAT)" "$(SLUG)" "$(TITLE)"
	python3 scripts/catalog.py

catalog:
	python3 scripts/catalog.py

check:
	scripts/check-anonymization.sh
	python3 scripts/catalog.py --check

.PHONY: site site-build
site:
	cd website && pnpm start

site-build:
	cd website && pnpm run build
