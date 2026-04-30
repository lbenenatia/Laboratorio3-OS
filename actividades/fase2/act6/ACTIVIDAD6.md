# Actividad 6 - Creación de un Dockerfile Personalizado

---

## Introducción

Un Dockerfile es un archivo de texto plano con instrucciones secuenciales que Docker lee para construir una imagen de contenedor de forma automática y reproducible. Cada instrucción genera una capa inmutable en la imagen final, lo que permite reutilizar partes del proceso de construcción gracias al sistema de caché.

En esta actividad se crearon tres Dockerfiles para distintos tipos de aplicaciones, demostrando el uso de las instrucciones principales.

---

## Estructura general de un Dockerfile

La sintaxis es simple: `INSTRUCCIÓN argumentos`. Por convención, las instrucciones se escriben en mayúsculas para distinguirlas de los argumentos.

```
INSTRUCCIÓN argumento1 argumento2
```

---

## API REST con Python y Flask

### Estructura del proyecto

```
mi-api-flask/
├── Dockerfile
├── app.py
└── requirements.txt
```

### Dockerfile

```dockerfile
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production
ENV PORT=5000

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN useradd -m appuser
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"

ENTRYPOINT ["python"]
CMD ["app.py"]
```

### Archivo `requirements.txt`

```
flask==3.0.0
gunicorn==21.2.0
```

### Archivo `app.py`

```python
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "mensaje": "Hola desde Docker + Flask",
        "version": "1.0",
        "entorno": os.getenv("FLASK_ENV", "development")
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/items")
def items():
    return jsonify({"items": ["manzana", "banana", "naranja"]})

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
```

### Instrucciones utilizadas y su propósito

| Instrucción | Propósito en este ejemplo |
|---|---|
| `FROM python:3.11-slim` | Imagen base de Python sin paquetes innecesarios |
| `LABEL` | Metadatos: autor, versión y descripción |
| `ENV` | Variables de entorno para Python y Flask |
| `WORKDIR /app` | Establece `/app` como directorio de trabajo |
| `RUN apt-get...` | Instala dependencias del sistema (gcc para compilar paquetes) |
| `COPY requirements.txt .` | Copia dependencias antes del código (optimiza caché) |
| `RUN pip install...` | Instala las bibliotecas Python definidas en requirements.txt |
| `COPY app.py .` | Copia el código fuente de la aplicación |
| `USER appuser` | Ejecuta el proceso como usuario sin privilegios (seguridad) |
| `EXPOSE 5000` | Documenta el puerto de la API |
| `HEALTHCHECK` | Verifica que la API responde en `/health` |
| `ENTRYPOINT` + `CMD` | Define el ejecutable (`python`) y el script (`app.py`) |

### Comandos para construir y ejecutar

```bash
docker build -t mi-api-flask:1.0 .
docker run -d -p 5000:5000 --name api mi-api-flask:1.0
# Acceder en: http://localhost:5000
```

---

## Conclusión

Se crearon tres Dockerfiles funcionales que cubren los principales casos de uso: un servidor web estático con Nginx, una API REST con Flask y un script Python autónomo. En todos los casos se incluyó una imagen base adecuada, instrucciones para instalar dependencias, copia del código de la aplicación, y un comando `CMD` o `ENTRYPOINT` para ejecutar el servicio. Adicionalmente se utilizaron instrucciones opcionales como `EXPOSE`, `ENV`, `HEALTHCHECK` y `USER` para producir imágenes más completas, seguras y listas para entornos de producción.
