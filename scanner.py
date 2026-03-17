import sys
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# 1. Cargar el modelo (usamos el base de la prueba anterior por ahora)
modelo_nombre = "microsoft/codebert-base"
tokenizer = AutoTokenizer.from_pretrained(modelo_nombre)
model = AutoModelForSequenceClassification.from_pretrained(modelo_nombre, num_labels=2)

# 2. Leer el código fuente que GitHub le pasará
archivo_codigo = sys.argv[1]
with open(archivo_codigo, 'r') as file:
    codigo = file.read()

# 3. Analizar y predecir
inputs = tokenizer(codigo, return_tensors="pt", truncation=True, max_length=512)
with torch.no_grad():
    outputs = model(**inputs)
    prediccion = torch.argmax(outputs.logits, dim=1).item()

if prediccion == 1:
    print(f"[ALERTA IA] Vulnerabilidad detectada en {archivo_codigo}")
    sys.exit(1) # Rompe el pipeline si hay error
else:
    print(f"[PASS IA] Código seguro en {archivo_codigo}")
    sys.exit(0) # Pasa el pipeline