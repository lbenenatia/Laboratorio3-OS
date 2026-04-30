# Actividad 5 - Introducción a Dockerfiles

---

## ¿Qué es un Dockerfile?

Un Dockerfile es un archivo de texto plano con instrucciones secuenciales que Docker lee para construir una imagen de contenedor de forma automática y reproducible. Cada instrucción genera una capa en la imagen final, lo que permite reutilizar partes del proceso de construcción gracias al sistema de caché.

## Estructura general

Un Dockerfile sigue una sintaxis simple: INSTRUCCIÓN argumentos. Las instrucciones no son sensibles a mayúsculas/minúsculas, pero por convención se escriben en mayúsculas para distinguirlas de los argumentos.

El widget de arriba muestra un Dockerfile realista con todas las instrucciones principales. Haz clic en cualquier línea para ver la explicación detallada, un ejemplo de uso y el consejo de buenas prácticas correspondiente.

## Agrupación conceptual de las instrucciones

Las instrucciones se pueden pensar en cuatro grupos:

* Base y metadatos — FROM, ARG, LABEL: establecen el punto de partida y la documentación de la imagen.
* Sistema de archivos — WORKDIR, COPY, ADD, VOLUME: controlan cómo se organiza y persiste el sistema de archivos del contenedor.
* Configuración del entorno — ENV, USER, EXPOSE, SHELL: definen el ambiente en el que correrá la aplicación.
* Ejecución y ciclo de vida — RUN, CMD, ENTRYPOINT, HEALTHCHECK, STOPSIGNAL: determinan qué se ejecuta, cuándo, y cómo Docker interactúa con el proceso del contenedor.

## Diferencias clave que suelen generar confusión

* COPY vs ADD: ambos copian archivos, pero ADD tiene superpoderes (descomprime tarballs, acepta URLs). Sin embargo, ese comportamiento implícito puede ser confuso — la convención es usar siempre COPY salvo que necesites explícitamente esas capacidades extra.
* CMD vs ENTRYPOINT: ENTRYPOINT fija el ejecutable del contenedor; CMD provee argumentos por defecto que pueden sobreescribirse en docker run. Usados juntos (`ENTRYPOINT ["node"] + CMD ["app.js"]`), ofrecen flexibilidad sin perder claridad.
* ENV vs ARG: ENV persiste en el contenedor en ejecución y la app puede leerla; ARG existe solo durante el docker build y luego desaparece.

## Instrucciones comunes en Dockerfiles

| Instrucción | Ejemplo | Explicación |
| :--- | :--- | :--- |
| FROM | `FROM python:3.9-slim` | Especifica la imagen base sobre la cual se construye. |
| RUN | `RUN pip install -r requirements.txt` | Ejecuta comandos durante la construcción de la imagen. |
| CMD | `CMD ["python", "app.py"]` | Comando por defecto que se ejecuta al iniciar el contenedor. |
| ENTRYPOINT | `ENTRYPOINT ["node"]` | Punto de entrada del contenedor. |
| COPY | `COPY . /app` | Copia archivos del host al contenedor. |
| ADD | `ADD https://example.com/file.tar.gz /app` | Copia archivos del host al contenedor. |
| WORKDIR | `WORKDIR /app` | Define el directorio de trabajo dentro del contenedor. |
| EXPOSE | `EXPOSE 80` | Documenta el puerto que la aplicación expone. |
| ENV | `ENV NODE_ENV=production` | Establece variables de entorno. |
| ARG | `ARG CACHE_BUSTER=12345` | Define variables de entorno. |
| VOLUME | `VOLUME ["/data"]` | Define un volumen. |
| USER | `USER node` | Define el usuario que ejecutará los comandos. |
| LABEL | `LABEL maintainer="Juan Perez"` | Añade metadatos a la imagen. |
| STOPSIGNAL | `STOPSIGNAL SIGTERM` | Define la señal que se enviará al contenedor para detenerlo. |
| HEALTHCHECK | `HEALTHCHECK --interval=30s --timeout=3s \ CMD curl -f http://localhost/` | Define el chequeo de salud del contenedor. |
| SHELL | `SHELL ["/bin/bash", "-c"]` | Define el shell por defecto. |