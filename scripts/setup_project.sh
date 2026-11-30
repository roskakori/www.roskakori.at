#!/bin/sh
set -ex
uv sync
uv run pre-commit install --install-hooks
