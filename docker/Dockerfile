ARG PYTHON_VERSION=3.13-alpine

# Stage 1: Install poetry into base image
FROM python:${PYTHON_VERSION} AS base-stage

# Install poetry
ENV POETRY_HOME="/opt/poetry"
RUN apk add --no-cache --no-check-certificate curl gcc libc-dev libffi-dev
RUN curl -sSL --insecure https://install.python-poetry.org | python3 -

# Stage 2: Install packages
FROM base-stage AS dependencies-stage

ENV PATH="$POETRY_HOME/bin:$PATH"

# Copy poetry files
WORKDIR /app
ADD pyproject.toml poetry.lock /app/

# Install Python packages
RUN poetry config virtualenvs.in-project true # Make sure that the virtualenv is created in the project directory
RUN poetry install --no-ansi --no-root

# Stage 3: Final image
FROM python:${PYTHON_VERSION}
ARG PACKAGE_VERSION=production

# Copy the virtualenv from the dependencies stage
COPY --from=dependencies-stage /app/.venv /app/.venv

# Add required files
ADD ./api/app /app
ADD ./web/dist/web/browser /static

WORKDIR /app

# Add the user (requires a homedir), set the group and set ownership
RUN addgroup -g 1000 app && \
    adduser --shell /sbin/nologin --disabled-password --uid 1000 --ingroup app app && \
    chown -R app:app /app

USER app

# Export port 80
EXPOSE 80

ENV APP_VERSION=${PACKAGE_VERSION}
ENV PATH="/app:/app/.venv/bin:$PATH"
ENV PYTHONPATH="${PYTHONPATH}:/app/src"

CMD ["fastapi", "run", "/app/main.py", "--port", "80", "--proxy-headers"]
