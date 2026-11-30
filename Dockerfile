# Official Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy BookLoop source code and other application files
COPY . .

# Expose Flask port
EXPOSE 5000

# Start BookLoop application
CMD ["python", "-m", "src.app"]
