# Actividad 1 - Introducción a Docker

---

## ¿Qué es Docker?

Docker es una plataforma de código abierto que permite empaquetar, distribuir y ejecutar aplicaciones dentro de entornos aislados llamados contenedores. Fue lanzado en 2013 y revolucionó la forma en que se desarrolla y despliega software, resolviendo el clásico problema de "en mi máquina funciona".

## Ventajas de Docker

### En el Desarrollo

- Entornos consistentes — todos los desarrolladores trabajan con exactamente el mismo entorno, sin importar su sistema operativo.
- Aislamiento de dependencias — cada proyecto puede tener sus propias versiones de librerías sin conflictos.
- Onboarding rápido — un nuevo desarrollador levanta el entorno completo con un solo comando.
- Reproducibilidad — si funciona en desarrollo, funciona en producción.

### En el Despliegue

- Portabilidad total — un contenedor corre igual en una laptop, un servidor on-premise o cualquier nube (AWS, GCP, Azure).
- Escalabilidad — los contenedores son livianos y arrancan en segundos, facilitando el escalado horizontal.
- CI/CD simplificado — las pipelines de integración y entrega continua se vuelven más predecibles.
- Eficiencia de recursos — múltiples contenedores comparten el kernel del sistema operativo, usando menos recursos que las máquinas virtuales.

---

## Contenedores vs. Máquinas Virtuales
Un punto clave para entender Docker es diferenciarlo de la virtualización tradicional:

|| Máquina Virtual | Contenedor Docker |
|-----------------|-------------------|-----------------
| Incluye | SO completo + App | Solo la App + sus dependencias
| Tamaño | Gigabytes | Megabytes
| Arranque | Minutos | Segundos
| Aislamiento | Total (hipervisor) | A nivel de proceso (kernel compartido)
| Portabilidad | Limitada | Alta

## Dockerfile
Es un archivo de texto con instrucciones paso a paso para construir una imagen. Es el punto de partida de todo.
### Imagen base
```docker
FROM node:18-alpine
```

### Directorio de trabajo dentro del contenedor
```docker
WORKDIR /app
```

### Copiar dependencias e instalarlas
```docker
COPY package*.json ./
RUN npm install
```

### Copiar el resto del código
```docker
COPY . .
```

### Puerto que expone la aplicación
```docker
EXPOSE 3000
```

### Comando que se ejecuta al iniciar el contenedor
```docker
CMD ["node", "server.js"]
```

Las instrucciones más comunes son:

| Instrucción      | Función                                  |
|------------------|------------------------------------------|
| FROM             | Define la imagen base                    |
| WORKDIR          | Establece el directorio de trabajo       |
| COPY / ADD       | Copia archivos al contenedor             |
| RUN              | Ejecuta comandos durante la construcción |
| EXPOSE           | Documenta el puerto que usa la app       |
| ENV              | Define variables de entorno              |
| CMD / ENTRYPOINT | Define el comando al iniciar             |

## Imagen docker
Una imagen es un snapshot inmutable que resulta de ejecutar el Dockerfile. Contiene todo lo necesario para correr la aplicación: código, runtime, librerías y configuración.
- Se construye con docker build.
- Se almacena localmente o en registros como Docker Hub, Amazon ECR o GitHub Container Registry.
- Es inmutable — nunca cambia una vez creada.
- Está formada por capas (layers), donde cada instrucción del Dockerfile genera una capa, lo que permite cachear y reutilizar partes de la imagen.
### Construir una imagen desde el Dockerfile
```docker
docker build -t mi-app:1.0 .
```

### Listar imágenes locales
```docker
docker images
```

## Contenedor
Un contenedor es una instancia viva de una imagen. Es el entorno aislado donde la aplicación realmente corre. Se puede comparar con la programación orientada a objetos: si la imagen es la clase, el contenedor es el objeto.
- Se crea con docker run.
- Es efímero por defecto, los datos se pierden al eliminarlo (a menos que uses volúmenes).
- Puede estar corriendo, detenido o pausado.
- Múltiples contenedores pueden crearse desde la misma imagen.

### Crear y ejecutar un contenedor
```docker
docker run -d -p 3000:3000 --name mi-contenedor mi-app:1.0
```

### Ver contenedores en ejecución
```docker
docker ps
```

### Detener un contenedor
```docker
docker stop mi-contenedor
```
