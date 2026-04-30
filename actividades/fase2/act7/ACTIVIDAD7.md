# Actividad 7 - Construcción y Ejecución de un Contenedor a Partir de un Dockerfile

---

## Estructura del Proyecto

El proyecto se organizó dentro de la carpeta `scripts/` con los siguientes archivos:

```
scripts/
├── app.py
├── Dockerfile
└── requirements.txt
```

---

## Dockerfile utilizado

El Dockerfile define una API REST con Flask, basada en la imagen oficial `python:3.11-slim`:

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

---

## 1. Construcción de la Imagen con `docker build`

### Comando utilizado

Desde dentro de la carpeta `scripts/`, se ejecutó:

```bash
docker build -t mi-api:1.0 .
```

### Explicación del comando

| Componente | Descripción |
|---|---|
| `docker build` | Comando principal para construir una imagen a partir de un Dockerfile |
| `-t mi-api:1.0` | Etiqueta la imagen con nombre `mi-api` y versión `1.0` |
| `.` | Contexto de build: indica que el Dockerfile y los archivos a copiar están en el directorio actual |

### Opciones comunes de `docker build`

| Flag | Descripción | Ejemplo |
|---|---|---|
| `-t` / `--tag` | Asigna nombre y versión a la imagen | `-t mi-api:1.0` |
| `--no-cache` | Reconstruye todas las capas ignorando el caché | `docker build --no-cache -t mi-api .` |
| `-f` / `--file` | Especifica un Dockerfile con otro nombre o ruta | `-f Dockerfile.prod` |
| `--build-arg` | Pasa valores a las instrucciones `ARG` del Dockerfile | `--build-arg ENV=prod` |
| `--target` | En builds multi-stage, construye hasta la etapa indicada | `--target builder` |
| `--platform` | Construye para una arquitectura específica | `--platform linux/amd64` |
| `--pull` | Descarga siempre la versión más reciente de la imagen base | `--pull` |
| `-q` / `--quiet` | Modo silencioso, solo imprime el ID de la imagen resultante | `-q` |

### Salida del proceso de build

![Docker_build](images/Docker_build.png)

### Verificación de la imagen creada

```bash
docker images mi-api
```

![Docker_images](images/Docker_images.png)


---

## 2. Ejecución del Contenedor con `docker run`

### Comando utilizado

```bash
docker run -d -p 5000:5000 --name mi-app mi-api:1.0
```

![Docker_run](images/Docker_run.png)

### Explicación del comando

| Componente | Descripción |
|---|---|
| `docker run` | Crea y ejecuta un nuevo contenedor a partir de una imagen |
| `-d` | Modo daemon/background: libera la terminal y corre el contenedor en segundo plano |
| `-p 5000:5000` | Mapea el puerto 5000 del host al puerto 5000 del contenedor (formato `HOST:CONTENEDOR`) |
| `--name mi-app` | Asigna el nombre `mi-app` al contenedor para referenciarlo fácilmente |
| `mi-api:1.0` | Nombre y tag de la imagen desde la cual se crea el contenedor |

### Comportamiento al ejecutar

Al correr `docker run`, Docker ejecuta automáticamente el comando definido en el Dockerfile:

```dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]
```

Esto equivale a ejecutar `python app.py` dentro del contenedor, lo que inicia el servidor Flask en el puerto 5000.

---

## 3. Verificación del Funcionamiento

### Verificar que el contenedor está activo

```bash
docker ps
```

![Docker_ps](images/Docker_ps.png)

El estado `Up About a minute (healthy)` confirma que el contenedor está corriendo y el healthcheck responde correctamente.

### Ver los logs del contenedor

```bash
docker logs mi-app
```

![Docker_logs](images/Docker_logs.png)

### Probar la API con curl (PowerShell)

```powershell
curl http://localhost:5000 -UseBasicParsing
```

### Respuesta obtenida

![Docker_curl](images/Docker_curl.png)

El `StatusCode: 200` confirma que la API responde correctamente. El cuerpo de la respuesta es el JSON definido en `app.py`, demostrando que el comando del Dockerfile se ejecutó como se esperaba.

---

## 4. Comandos de Diagnóstico Adicionales

| Comando | Descripción |
|---|---|
| `docker ps` | Lista los contenedores en ejecución |
| `docker logs mi-app` | Muestra la salida del proceso principal |
| `docker logs -f mi-app` | Muestra los logs en tiempo real |
| `docker stats mi-app` | Muestra el uso de CPU, memoria y red |
| `docker stop mi-app` | Detiene el contenedor |
| `docker rm mi-app` | Elimina el contenedor |

---

## Conclusión

Se demostró el ciclo completo de construcción y ejecución de un contenedor Docker:

1. Se construyó la imagen personalizada usando `docker build -t mi-api:1.0 .` a partir del Dockerfile ubicado en la carpeta `scripts/`.
2. Se explicaron las opciones más comunes del comando `docker build`, destacando `-t` para el etiquetado de la imagen.
3. Se ejecutó el contenedor con `docker run -d -p 5000:5000 --name mi-app mi-api:1.0`, mapeando el puerto y corriendo en segundo plano.
4. Se verificó el correcto funcionamiento mediante `docker ps`, `docker logs` y una petición HTTP que devolvió un `StatusCode 200` con la respuesta JSON esperada de la API Flask.