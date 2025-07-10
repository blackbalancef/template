FROM python:3.12-slim

WORKDIR /docker_app

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

RUN curl -LsSf https://astral.sh/uv/install.sh \
  | UV_UNMANAGED_INSTALL=/usr/local/bin sh

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

COPY pyproject.toml uv.lock ./

RUN uv venv --python 3.12
RUN uv sync

ENV PATH="/docker_app/.venv/bin:${PATH}"

COPY . .

CMD ["sh", "-c", "uv run uvicorn main:app --host 0.0.0.0 --port $APP_PORT"]
