FROM python:3.13-slim-bullseye

RUN apt-get update && apt-get install -y \
  gcc \
  curl \
  libpq-dev \
  python3-dev && \
  useradd -ms /bin/bash user && \
  rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --upgrade --root-user-action=ignore pip setuptools wheel poetry

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false \
  && poetry install

COPY . ./

RUN chown -R user:user /app

USER user

RUN chmod +x ./scripts/run_migrations.sh

ENTRYPOINT ["sh", "-c", "./scripts/run_migrations.sh && python __main__.py"]
