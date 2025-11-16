FROM python:3.12-slim

# Avoid Python buffering
ENV PYTHONUNBUFFERED=1

# Set work directory inside the container
WORKDIR /app

# Install system dependencies (optional, but safe)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code (will be overridden by volume in dev)
COPY . .

# Expose Django dev server port
EXPOSE 8000

# Default command (compose can override)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
