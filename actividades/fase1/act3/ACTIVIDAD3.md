# Actividad 3 - Ejecución de un Contenedor de Imagen Predefinida

---

El primer comando ejecutado es el siguiente:
```powershell
docker run hello-world
```

### Output del comando

A continuacion se muestra la salida obtenida por la terminal:

![Docker_Hello_World](images/Docker_Hello_World.png)

### Análisis de la salida

`Unable to find image 'hello-world:latest' locally`
Docker primero busca la imagen en tu máquina. Como no existe, la descarga de Docker Hub. Las próximas veces que corras el mismo comando, este mensaje no aparece.

`Pulling from library/hello-world`
Docker descarga la imagen oficial desde el repositorio público de Docker Hub.

`Hello from Docker!`
Es la salida del binario que corre dentro del contenedor. Confirma que el contenedor se ejecutó correctamente.

#### Los 4 pasos que describe el propio contenedor:

| Paso | Qué ocurre                                                                                  |
|------|---------------------------------------------------------------------------------------------|
| 1    | El cliente Docker (tu terminal) le habla al Docker daemon (el servicio que corre en tu OS). |
| 2    | El daemon descargó la imagen hello-world de Docker Hub.                                     |
| 3    | El daemon creó un contenedor nuevo a partir de esa imagen y ejecutó el binario.             |
| 4    | La salida del binario viajó del daemon → cliente → tu terminal.                             |