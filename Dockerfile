FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose both ports
EXPOSE 8000 7860

# Start FastAPI and Gradio together
CMD ["sh", "-c", "uvicorn api:app --host 0.0.0.0 --port 8000 & python ui/gradio_app.py"]