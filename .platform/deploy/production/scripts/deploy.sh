#!/usr/bin/env sh
set -eu
# CI/CD only
${DOCKER_COMPOSE:-docker compose} pull
${DOCKER_COMPOSE:-docker compose} up -d
