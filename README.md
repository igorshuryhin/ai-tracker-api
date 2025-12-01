# AI Tracker API

This is a project that includes backend services, configured to run in development and production environments using Docker Compose.

## Prerequisites

- Docker
- Docker Compose

## Environment Setup

Before running the project, you need to set up environment variables in the following locations:

1. Root directory: `.env`

Make sure to populate all required environment variables in these files before starting the services.

## Running the Project

### Production Environment

To run the project in production mode:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

This will start all services in detached mode with production configurations.

### Development Environment

To run the project in development mode with hot-reload:

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up --watch
```

This will start all services in development mode with hot-reload enabled for services.

## Stopping the Services

To stop all running services:

```bash
docker compose down
```

For production services:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml down
```

For development services:

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml down
```
