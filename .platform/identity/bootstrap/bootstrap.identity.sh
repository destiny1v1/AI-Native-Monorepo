#!/usr/bin/env sh
set -eu
ENVIRONMENT="${1:-production}"
ROLE="${2:-readonly}"
python "$(dirname "$0")/bootstrap_identity.py" --environment "$ENVIRONMENT" --role "$ROLE"
