FROM python:3.9-slim

# Instalar dependencias
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Pre-descargar el modelo de HuggingFace en la imagen para que el escaneo sea instantáneo
RUN python -c "from transformers import AutoTokenizer, AutoModelForSequenceClassification; AutoTokenizer.from_pretrained('microsoft/codebert-base'); AutoModelForSequenceClassification.from_pretrained('microsoft/codebert-base', num_labels=2)"

# Copiar el script
COPY scanner.py .

# El contenedor ejecutará el script por defecto
ENTRYPOINT ["python", "scanner.py"]