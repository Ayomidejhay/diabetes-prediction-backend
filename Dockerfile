# ==============================================================================
# Build Stage: Compile and install dependencies
# ==============================================================================
FROM python:3.9-slim AS builder

# Set build directory
WORKDIR /build

# Install build-essential for packages compiling native extensions
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies globally in the builder stage (without --user)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ==============================================================================
# Run Stage: Runtime environment
# ==============================================================================
FROM python:3.9-slim AS runner

WORKDIR /app

# Copy the entire /usr/local directory from builder to runner
# This copies all global packages and command line entrypoints (like uvicorn)
COPY --from=builder /usr/local /usr/local

# Python environment variables for container stability
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Copy FastAPI entrypoint and model binary
COPY main.py .
COPY diabetes_logistic_regression_model.pkl .

# Expose FastAPI standard port
EXPOSE 8000

# Create and switch to non-root application user for improved container security
RUN useradd -u 10001 -m appuser && \
    chown -R appuser:appuser /app
USER appuser

# Run server with Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
