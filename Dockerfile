FROM python:3.12-slim AS base

WORKDIR /app
COPY app.py .

FROM base AS lint

COPY test_app.py .
RUN pip install --no-cache-dir ruff==0.11.13
RUN ruff check app.py test_app.py

FROM base AS test

COPY test_app.py .
RUN python -m unittest -v

FROM base AS runtime

EXPOSE 8080

CMD ["python", "app.py"]
