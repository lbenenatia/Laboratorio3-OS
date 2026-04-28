# Actividad 4 - Comandos básicos de Docker

---

## Comandos fundamentales

|    | Comando                                              | Descripción                                                                                                             |
|----|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| 1  | `docker ps`                                          | Lista los contenedores en ejecución.                                                                                    |
| 2  | `docker ps -a`                                       | Lista todos los contenedores (en ejecución y detenidos).                                                                |
| 3  | `docker stop <nombre_del_contenedor>`                | Detiene un contenedor en ejecución.                                                                                     |
| 4  | `docker start <nombre_del_contenedor>`               | Inicia un contenedor detenido.                                                                                          |
| 5  | `docker rm <nombre_del_contenedor>`                  | Elimina un contenedor detenido.                                                                                         |
| 6  | `docker images`                                      | Lista las imágenes descargadas localmente.                                                                              |
| 7  | `docker rmi <nombre_de_la_imagen>`                   | Elimina una imagen local.                                                                                               |
| 8  | `docker run -d -p 3000:80 <nombre_de_la_imagen>`     | Crea y ejecuta un contenedor en segundo plano, mapeando el puerto 80 del contenedor al puerto 3000 de la máquina local. |
| 9  | `docker logs <nombre_del_contenedor>`                | Muestra los logs de un contenedor.                                                                                      |
| 10 | `docker exec -it <nombre_del_contenedor> <comando>`  | Ejecuta un comando dentro de un contenedor en ejecución.                                                                |

---

## Outputs


### Comando 1: `docker ps`

```powershell
docker ps
```

_Output_:

![docker_ps_output](images/Docker_ps_Output.png)

### Comando 2: `docker ps -a`

```powershell
docker ps -a
```

_Output_:

![docker_ps_a_output](images/Docker_ps_a_Output.png)

### Comando 3: `docker stop <nombre_del_contenedor>`

```powershell
docker stop sad_wiles
```

_Output_:

![docker_stop_output](images/Docker_stop_Output.png)

### Comando 4: `docker start <nombre_del_contenedor>`

```powershell
docker start sad_wiles
```

_Output_:

![docker_start_output](images/Docker_start_Output.png)

### Comando 5: `docker rm <nombre_del_contenedor>`

```powershell
docker rm sad_wiles
```

_Output_:

![docker_rm_output](images/Docker_rm_Output.png)

### Comando 6: `docker images`

```powershell
docker images
```

_Output_:

![docker_images_output](images/Docker_images_Output.png)

### Comando 7: `docker rmi <nombre_de_la_imagen>`

```powershell
docker rmi hello-world
```

_Output_:

![docker_rmi_output](images/Docker_rmi_Output.png)

### Comando 8: `docker run -d -p 3000:80 <nombre_de_la_imagen>`

```powershell
docker run -d -p 3000:80 hello-world
```

_Output_:

![docker_run_output](images/Docker_run_Output.png)

### Comando 9: `docker logs <nombre_del_contenedor>`

```powershell
docker logs angry_mccarthy
```

_Output_:

![docker_logs_output](images/Docker_logs_Output.png)

### Comando 10: `docker exec -it <nombre_del_contenedor> <comando>`

```powershell
docker exec -it angry_mccarthy sh
```

_Output_:

![docker_exec_output](images/Docker_exec_Output.png)

