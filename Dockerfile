FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBIAN_FRONTEND=noninteractive

WORKDIR /app

# Install system dependencies (e.g., ffmpeg for audio manipulation if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create directory for output audio and model caches
RUN mkdir -p /app/data/output /app/data/cache

# Define a volume for persisted data
VOLUME ["/app/data"]

# Run the MCP server
# Note: FastMCP usually communicates via stdin/stdout for stdio transport
CMD ["python", "server.py"]
