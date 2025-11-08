@echo off
ECHO --- Iniciando Simulador de Banco (vía Docker) ---

ECHO (Paso 1/2) Construyendo la imagen de Docker...
ECHO Esto puede tardar varios minutos la primera vez.
docker build -t simulador-banco .

ECHO.
ECHO (Paso 2/2) Ejecutando el contenedor...
ECHO.
ECHO >> ¡LISTO! Accede a la simulacion en tu navegador:
ECHO >> http://localhost:8501
ECHO.
ECHO (Presiona CTRL+C en esta ventana para detener la simulacion)

docker run -p 8501:8501 --rm --name simulador-banco-app simulador-banco

ECHO --- Simulacion detenida. Adios! ---