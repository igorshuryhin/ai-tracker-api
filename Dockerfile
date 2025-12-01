# -------- Base --------

FROM python:3.13.5-slim-bookworm AS base

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

ARG BACKEND_PORT

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

RUN apt-get update && apt-get install -y curl

# -------- Prod --------

FROM base AS prod

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-dev

COPY . .

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev

EXPOSE ${BACKEND_PORT}

ENTRYPOINT /app/.venv/bin/fastapi run src/ai_tracker_api/main.py \
  --port ${BACKEND_PORT} \
  --host 0.0.0.0 \
  --root-path ${BACKEND_ROOT_PATH}



# -------- Dev --------

FROM base AS dev

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --no-install-project

COPY . .

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync

EXPOSE ${BACKEND_PORT}

ENTRYPOINT /app/.venv/bin/fastapi dev src/ai_tracker_api/main.py \
  --port ${BACKEND_PORT} \
  --host 0.0.0.0 \
  ${BACKEND_ROOT_PATH:+--root-path $BACKEND_ROOT_PATH}


