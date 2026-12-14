#!/usr/bin/env bash
set -e
cd "$(git rev-parse --show-toplevel)"
git config core.hooksPath .githooks
chmod +x .githooks/pre-commit
echo "Hook instalado (core.hooksPath=.githooks)."
