FROM python:3.12-slim

WORKDIR /app

#Copiamos solo el requirements primero
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código
COPY . .

# Exponemos el puerto
EXPOSE 5000

# Arrancamos Flask exponiendo al exterior
CMD ["python", "app.py"]
