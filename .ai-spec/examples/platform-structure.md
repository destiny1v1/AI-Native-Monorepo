# AIDA Platform Structure Example

```text
.platform/
  ai/
  architecture/
  deploy/
  environments/
  pipelines/
  playbooks/
  monitoring/
  runtime/
  security/
  tools/
```

## Production server profile

```text
.platform/deploy/production/
  README.md
  connection.yaml
  ssh/
    id_ed25519.example
    known_hosts.example
  services/
    api/index.yaml
    redis/index.yaml
  docker/
    docker-compose.prod.yml.example
  scripts/
    healthcheck.sh
    collect-log.sh
```

AI should read `.platform/deploy/production/connection.yaml` and service profiles instead of guessing server, container, and log commands.
