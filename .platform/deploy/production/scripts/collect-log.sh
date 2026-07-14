#!/usr/bin/env sh
set -eu
${DOCKER_COMPOSE:-docker compose} logs --tail=200 "$1"
