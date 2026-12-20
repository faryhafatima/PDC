# Chapter 7, Recipe 4: build an image for the Flask app.
# The book uses python:alpine3.7, which is out of date. This uses a current slim image.
FROM python:3.12-slim

WORKDIR /app

# Install dependencies first, so Docker can cache this layer when only code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code.
COPY dockerize.py .

# The app listens on port 5000 inside the container.
EXPOSE 5000

CMD ["python", "dockerize.py"]
