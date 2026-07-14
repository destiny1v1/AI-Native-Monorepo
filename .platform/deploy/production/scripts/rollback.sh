#!/usr/bin/env sh
set -eu
# CI/CD only rollback placeholder
${DOCKER_COMPOSE:-docker compose} up -d
