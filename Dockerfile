FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

# Run the build script to generate the model during build time
RUN python scripts/build_model.py

# Expose port
EXPOSE 5000

# Run with Gunicorn
CMD ["gunicorn", "--config", "gunicorn_config.py", "run:app"]
