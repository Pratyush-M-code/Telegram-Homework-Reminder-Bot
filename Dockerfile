FROM python:3.14-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

# Copy dependency files first for better layer caching
COPY pyproject.toml uv.lock ./

# Install dependencies (no dev deps, frozen lockfile)
RUN uv sync --frozen --no-dev

# Copy the rest of the application
# NOTE: setting.toml must exist locally (with your real token and
# channel ID filled in) before building, since it gets baked into
# the image here. Keep setting.toml in .gitignore so it never
# reaches your public GitHub repo.
COPY . .

# Run migrations on startup, then start the bot
CMD ["sh", "-c", "uv run alembic upgrade head && uv run python -m bot"]
