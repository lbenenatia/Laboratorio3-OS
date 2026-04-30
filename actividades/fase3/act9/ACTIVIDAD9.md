# Actividad 9 - Ejecución de Contenedores con Diferentes Sistemas Operativos

## Sistemas operativos seleccionados

Para esta actividad se seleccionaron **Ubuntu 22.04** como imagen base, disponible oficialmente en Docker Hub.

---

## 1. Creación del contenedor

### Ubuntu 22.04

Se ejecutó el siguiente comando para descargar la imagen y crear el contenedor de forma interactiva:

```bash
docker run -it --name cnt-ubuntu ubuntu:22.04 bash
```

![Descarga y ejecución de la imagen Ubuntu](images/Docker_ubuntu_run.png)

![Contenedor Ubuntu corriendo](images/Docker_run_ctn.png)

### Acceso con docker exec

Con el contenedor activo, se abrió una segunda terminal y se accedió al contenedor en ejecución mediante:

```bash
docker exec -it cnt-ubuntu bash
```

![Acceso al contenedor con docker exec](images/Docker_exec_ctn.png)

---

## 2. Exploración del sistema operativo

### 2.1 Información del sistema operativo

Se verificó la identidad del sistema operativo y la versión del kernel:

```bash
cat /etc/os-release
```

```bash
uname -a
```

![cat /etc/os-release](images/Docker_cat_1.png)

![uname -a](images/Docker_uname.png)

> El comando `uname -a` muestra el kernel del host, no el de Ubuntu, ya que los contenedores Docker comparten el kernel de la máquina anfitriona.

---

### 2.2 Sistema de archivos

Se exploró la estructura de directorios del contenedor:

```bash
ls -la /
```

```bash
ls /etc
```

```bash
ls /usr
```

![ls -la /](images/Docker_ls_1.png)

![ls /etc](images/Docker_ls_2.png)

![ls /usr](images/Docker_ls_3.png)

Se observa la estructura estándar de un sistema Linux: `/bin`, `/etc`, `/usr`, `/var`, `/home`, entre otros. Al tratarse de una imagen base, el sistema de archivos es mínimo comparado con una instalación completa.

---

### 2.3 Variables de entorno

```bash
env
```

![Variables de entorno](images/Docker_env.png)

Las variables de entorno del contenedor incluyen `PATH`, `HOSTNAME` (el ID del contenedor), `TERM` y `HOME`. Las variables definidas con `ENV` en el Dockerfile también aparecen aquí.

---

### 2.4 Archivos de configuración del sistema

Se inspeccionaron archivos clave del sistema:

```bash
cat /etc/hosts
cat /etc/resolv.conf
cat /etc/passwd
```

![cat /etc/hosts y /etc/resolv.conf](images/Docker_cat_2.png)

![cat /etc/passwd](images/Docker_cat_3.png)

![Archivo de configuración adicional](images/Docker_cat_4.png)

- `/etc/hosts` muestra la IP interna asignada por Docker al contenedor (rango `172.17.0.x`).
- `/etc/resolv.conf` apunta al DNS interno de Docker (`127.0.0.11`), que resuelve nombres de otros contenedores en la misma red.
- `/etc/passwd` lista los usuarios del sistema. Por defecto, el proceso corre como `root`.

---

### 2.5 Procesos en ejecución

```bash
ps aux
```

![Procesos activos](images/Docker_ps.png)

A diferencia de un sistema operativo completo, un contenedor minimal tiene muy pocos procesos activos. El PID 1 corresponde al proceso principal definido en el Dockerfile (en este caso `bash`), lo que ilustra el principio de un proceso por contenedor.

---

### 2.6 Usuario actual

```bash
whoami
```

![whoami](images/Docker_whoami.png)

El contenedor corre como `root` por defecto. En entornos de producción, se recomienda definir un usuario sin privilegios mediante la instrucción `USER` en el Dockerfile para reducir la superficie de ataque.

---

### 2.7 Gestión de paquetes

Se listaron los paquetes instalados en el contenedor:

```bash
apt list --installed 2>/dev/null | head -20
```

![apt list --installed](images/Docker_apt.png)

Luego se instaló `curl` para verificar el funcionamiento del gestor de paquetes:

```bash
apt-get update && apt-get install -y curl
```

![apt-get update](images/Docker_apt-get_1.png)

![apt-get install curl](images/Docker_apt-get_2.png)

```bash
curl --version
```

![curl --version](images/Docker_curl_version.png)

La instalación fue exitosa, confirmando que `apt` funciona correctamente dentro del contenedor Ubuntu y que el contenedor tiene acceso a internet para descargar paquetes.

---

## 3. Comandos utilizados — resumen

| Categoría | Comando | Propósito |
|---|---|---|
| Creación | `docker run -it ubuntu:22.04 bash` | Crear contenedor interactivo |
| Acceso | `docker exec -it cnt-ubuntu bash` | Entrar a contenedor en ejecución |
| SO | `cat /etc/os-release` | Identificar distribución y versión |
| Kernel | `uname -a` | Información del kernel |
| Archivos | `ls -la /` | Estructura del sistema de archivos |
| Config | `cat /etc/hosts` | Red interna del contenedor |
| Procesos | `ps aux` | Procesos activos |
| Entorno | `env` | Variables de entorno |
| Usuario | `whoami` | Usuario en ejecución |
| Paquetes | `apt list --installed` | Paquetes presentes |
| Paquetes | `apt-get install -y curl` | Instalar nueva herramienta |

---

## 4. Observaciones

**Kernel compartido:** El resultado de `uname -a` dentro del contenedor muestra el kernel del host (en este caso el servidor Ubuntu de Azure), no un kernel propio. Esto confirma que Docker no virtualiza el hardware sino que comparte el kernel del sistema anfitrión mediante namespaces y cgroups.

**Sistema de archivos mínimo:** La imagen `ubuntu:22.04` incluye solo los paquetes esenciales. Herramientas comunes como `curl`, `wget` o `ping` no están preinstaladas y deben agregarse manualmente o mediante el Dockerfile.

**Red interna de Docker:** Cada contenedor recibe una IP en el rango `172.17.0.x` de la red `docker0`. El DNS interno `127.0.0.11` permite la resolución de nombres entre contenedores.

**Seguridad:** Por defecto el contenedor corre como `root`. Esto es aceptable para exploración y desarrollo, pero en producción debe mitigarse con la instrucción `USER` en el Dockerfile.

---

## Conclusión

Se crearon y exploraron contenedores basados en Ubuntu 22.04 usando `docker run` y `docker exec -it`. La exploración del sistema de archivos, procesos, variables de entorno, configuración de red y gestión de paquetes permitió verificar las características básicas del sistema operativo dentro del contenedor, comprobando que Docker provee un entorno Linux aislado y funcional sobre el kernel del host.