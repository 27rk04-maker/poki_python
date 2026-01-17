# Use official Python lightweight image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code and data
COPY . .

# Expose port (adjust if necessary)
EXPOSE 5000

# Start the application using Waitress (production-ready)
CMD ["python", "app.py"]
