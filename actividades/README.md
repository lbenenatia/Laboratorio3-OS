# Laboratorio 3 - Sistemas Operativos y Docker

## Descripción

Este repositorio contiene las actividades prácticas del laboratorio de Docker, orientadas a comprender el ciclo completo de trabajo con contenedores: desde la construcción de imágenes personalizadas hasta la ejecución e inspección de contenedores basados en distintos sistemas operativos.

Las actividades se desarrollaron de forma progresiva, partiendo de los conceptos fundamentales de Dockerfile hasta llegar a la ejecución y administración de herramientas específicas dentro de contenedores en ejecución.

---

## Actividades realizadas

### Introducción a Dockerfiles
Se estudió el propósito y la estructura general de un Dockerfile, analizando en detalle cada una de sus instrucciones principales: `FROM`, `RUN`, `CMD`, `ENTRYPOINT`, `COPY`, `ADD`, `WORKDIR`, `EXPOSE`, `ENV`, `ARG`, `VOLUME`, `USER`, `LABEL`, `HEALTHCHECK`, `STOPSIGNAL` y `SHELL`. Se explicó el rol de cada instrucción dentro del proceso de construcción de imágenes y las buenas prácticas asociadas a su uso.

### Creación de un Dockerfile personalizado
Se crearon Dockerfiles funcionales para distintos tipos de aplicaciones: un servidor web estático con Nginx, una API REST con Flask y un script Python autónomo. En todos los casos se aplicaron buenas prácticas como el uso de imágenes base ligeras, optimización del caché de capas, limpieza de dependencias temporales y ejecución con usuarios sin privilegios.

### Construcción y ejecución de contenedores
Se demostró el uso de `docker build` para construir imágenes personalizadas a partir de Dockerfiles, explicando sus flags más relevantes (`-t`, `--no-cache`, `--build-arg`, `--platform`, entre otros). Se ejecutaron los contenedores resultantes con `docker run` y se verificó su correcto funcionamiento mediante `docker ps`, `docker logs` y peticiones HTTP reales a la API Flask desplegada, obteniendo respuestas `200 OK` con el contenido esperado.

### Selección y comparación de sistemas operativos
Se investigaron las principales imágenes base disponibles en Docker Hub: Ubuntu, Debian, Alpine Linux, Fedora, CentOS y BusyBox. Se realizó una comparación detallada entre Ubuntu 22.04 y Debian bookworm-slim, analizando tamaño de imagen, gestor de paquetes, versiones de software disponibles, casos de uso reales, ventajas y desventajas de cada uno.

### Ejecución de contenedores con diferentes sistemas operativos
Se crearon y ejecutaron contenedores basados en Ubuntu 22.04 y Debian bookworm-slim. Mediante `docker exec -it` se accedió a la línea de comandos de cada contenedor y se exploraron sus características: estructura del sistema de archivos, información del SO, kernel compartido con el host, procesos activos, variables de entorno, configuración de red interna de Docker y gestión de usuarios.

### Ejecución de herramientas específicas
Se instalaron y demostraron herramientas características del ecosistema Ubuntu/Debian dentro de los contenedores. Se trabajó en profundidad con `apt` y `dpkg`, cubriendo búsqueda de paquetes, consulta de metadatos, actualización de repositorios, instalación, inspección de archivos instalados y desinstalación. Se documentó la diferencia entre `apt` como gestor de alto nivel y `dpkg` como capa de bajo nivel.

---

## Tecnologías utilizadas

- Docker Engine
- Ubuntu 22.04 (imagen base)
- Debian bookworm-slim (imagen base)
- Python 3.11 + Flask
- Nginx (Alpine)
- Azure Virtual Machine (entorno de ejecución)
- PowerShell (cliente local)

---

## Conclusión

A lo largo de las actividades se recorrió el flujo completo de trabajo con Docker: definición de imágenes mediante Dockerfiles, construcción con `docker build`, ejecución con `docker run`, acceso interactivo con `docker exec`, e inspección y administración del entorno interno del contenedor. Se comprobó en la práctica que Docker provee entornos Linux aislados y reproducibles sobre el kernel del host, y que la elección de la imagen base impacta directamente en el tamaño, las herramientas disponibles y el comportamiento del contenedor. La combinación de Ubuntu y Debian como sistemas operativos de estudio permitió observar sus similitudes a nivel de gestión de paquetes y sus diferencias en filosofía, tamaño y disponibilidad de software.