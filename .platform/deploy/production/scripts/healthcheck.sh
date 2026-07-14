#!/usr/bin/env sh
set -eu
${DOCKER_COMPOSE:-docker compose} ps
