FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    ghostscript \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY pyproject.toml ./

ENV OMARCHY_PYTHON_TOOLS_DOWNLOAD_DIR=/app/downloads
ENV OMARCHY_PYTHON_TOOLS_MAX_PDF_SIZE_MB=50

CMD ["python", "src/python/main.py"]
