# One command an agent runs before reporting done.
set shell := ["bash", "-euo", "pipefail", "-c"]

check: grammar index hygiene

# Needs: python3 -m venv .venv && .venv/bin/pip install lark==1.3.1
grammar:
    @.venv/bin/python scripts/check_examples.py

index:
    @python3 scripts/build_index.py --check

# Also run every example: just engine path/to/glot
engine glot:
    @.venv/bin/python scripts/check_examples.py --glot {{glot}}

hygiene:
    @python3 scripts/check_repo_hygiene.py
    @python3 scripts/check_public.py | tail -n 20
