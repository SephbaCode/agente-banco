# Usa la versión de Python que sabemos que funciona
FROM python:3.12-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia primero el archivo de requerimientos
COPY requirements.txt .

# Instala las dependencias (sin caché para que la imagen sea más limpia)
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo tu código al contenedor
# (El .dockerignore evitará que se copie .venv)
COPY . .

# Expone el puerto que usa Streamlit
EXPOSE 8501

# Comando para ejecutar la app cuando inicie el contenedor
CMD ["streamlit", "run", "app.py"]