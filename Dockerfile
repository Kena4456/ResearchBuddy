# 1. Use a lightweight Python 3.11 image
FROM python:3.11-slim

# 2. Prevent Python from writing .pyc files and buffering stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set work directory
WORKDIR /app

ENV PYTHONPATH=/app

# 4. Install system dependencies (needed for PyMuPDF)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 5. Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the rest of the application
COPY . .

# 7. Create data directory for ChromaDB and PDF storage
RUN mkdir -p data/pdfs data/chroma_db

# 8. Run the app
CMD ["python", "app/main.py"]