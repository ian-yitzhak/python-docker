# Dockerized Django Example

Lightweight Django project preconfigured to run inside Docker with a single health-check endpoint.

## Requirements

- Docker & Docker Compose (Docker Compose V2 syntax is used via `docker compose`).

## Getting started

1. **Build the container image**

   ```bash
   docker compose build
   ```

2. **Run the development stack**

   ```bash
   docker compose up
   ```

   The Django development server will listen on `http://localhost:8000` once the containers finish booting.

3. **Stop the stack**

   ```bash
   docker compose down
   ```

## Development helpers

- Run Django management commands inside the container:

  ```bash
  docker compose run --rm web python manage.py check
  ```

- The `entrypoint.sh` script automatically applies migrations before handing control back to the command specified by Docker (the default command starts the dev server).

## Notes

- Volumes are mounted so you can edit files on the host and immediately see behavior in the container.
- Switch `DEBUG` or other Django settings by extending `settings.py` or using environment variables in `docker-compose.yml`.
