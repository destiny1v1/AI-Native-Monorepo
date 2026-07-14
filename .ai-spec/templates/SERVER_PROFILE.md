# Server Profile Template

Use this template for `.platform/deploy/<environment>/connection.yaml`.

```yaml
name: production
environment: production

server:
  host: ${PROD_HOST}
  port: 22
  user: ${PROD_USER}

roles:
  - gateway
  - api
  - mysql
  - redis

ssh:
  key: ssh/id_ed25519
  known_hosts: ssh/known_hosts

working_directory: /data/platform

docker:
  compose: docker compose
  compose_file: docker/docker-compose.prod.yml

services:
  api:
    container: platform-api
    health: /health
    logs: docker compose logs api
  gateway:
    container: gateway
    logs: docker compose logs gateway

commands:
  status: docker compose ps
  logs_api: docker compose logs api
  healthcheck: scripts/healthcheck.sh

permissions:
  ai_default: readonly
  deploy: ci_only
```
