# Actividad 10 - Ejecución de Aplicaciones o Herramientas Específicas

## Introducción

Ubuntu, al estar basado en Debian, utiliza el sistema de gestión de paquetes **APT** (Advanced Package Tool) junto con **dpkg** como capa de bajo nivel. Esta combinación es una de las características más distintivas del ecosistema Debian/Ubuntu y es fundamental para la administración del sistema.

- `dpkg` — gestor de bajo nivel: instala, elimina e inspecciona paquetes `.deb` directamente.
- `apt` / `apt-get` — gestor de alto nivel: resuelve dependencias automáticamente y se comunica con repositorios remotos.

Todas las demostraciones se realizaron dentro de un contenedor Docker basado en `ubuntu:22.04`, accedido mediante:

```bash
docker exec -it cnt-ubuntu bash
```

---

## 1. APT — Advanced Package Tool

### 1.1 Versión de apt

```bash
apt --version
```

![Versión de apt](images/Docker_apt_version.png)

Confirma que `apt` está disponible en el contenedor y muestra su versión actual. En Ubuntu 22.04, apt gestiona los repositorios oficiales de Canonical así como PPAs adicionales.

---

### 1.2 Buscar paquetes — `apt-cache search`

```bash
apt-cache search network | head -20
```

![apt-cache search](images/Docker_apt-cache_1.png)

`apt-cache search` consulta la base de datos local de paquetes disponibles sin necesitar conexión al repositorio. Devuelve una lista de paquetes cuyo nombre o descripción coincide con el término buscado.

---

### 1.3 Ver información detallada de un paquete — `apt-cache show`

```bash
apt-cache show curl
```

![apt-cache show curl](images/Docker_apt-cache_2.png)

Muestra metadatos completos del paquete: versión, arquitectura, tamaño instalado, dependencias, descripción y origen. Es útil para verificar qué se instalará antes de ejecutar `apt-get install`.

---

### 1.4 Actualizar repositorios — `apt-get update`

```bash
apt-get update
```

![apt-get update](images/Docker_apt-get.png)

Descarga la lista actualizada de paquetes disponibles desde los repositorios configurados en `/etc/apt/sources.list`. No instala ni actualiza ningún paquete — solo refresca el índice local. Es el primer paso obligatorio antes de cualquier instalación.

---

### 1.5 Listar paquetes instalados — `apt list`

```bash
apt list --installed 2>/dev/null
```

![apt list --installed](images/Docker_apt-list_1.png)

Lista todos los paquetes actualmente instalados en el contenedor con su versión y arquitectura. La imagen base `ubuntu:22.04` incluye un conjunto mínimo de paquetes, significativamente menor al de una instalación completa de Ubuntu.

---

### 1.6 Instalar y desinstalar un paquete — `wget`

Se instaló `wget` como demostración del ciclo completo de gestión de paquetes:

```bash
apt-get install -y wget
wget --version
```

![Instalación de wget](images/Docker_wget_install.png)

`apt-get` resolvió automáticamente las dependencias de `wget` y lo instaló desde los repositorios de Ubuntu. El flag `-y` confirma la instalación sin requerir interacción del usuario.

Luego se desinstaló para demostrar la función de remoción:

```bash
apt-get remove -y wget
wget --version
```

![Remoción de wget](images/Docker_wget_remove.png)

Tras ejecutar `apt-get remove`, el comando `wget` deja de estar disponible y el sistema devuelve un error `command not found`, confirmando que la desinstalación fue exitosa.

---

## 2. DPKG — Gestor de paquetes de bajo nivel

`dpkg` es la herramienta que opera por debajo de `apt`. Mientras que `apt` maneja repositorios y dependencias, `dpkg` trabaja directamente con archivos `.deb` ya descargados.

### 2.1 Versión de dpkg

```bash
dpkg --version
```

![Versión de dpkg](images/Docker_dpkg_1.png)

---

### 2.2 Listar paquetes instalados — `dpkg -l`

```bash
dpkg -l | head -20
```

![dpkg -l](images/Docker_dpkg_2.png)

La salida de `dpkg -l` muestra una tabla con tres columnas de estado, el nombre del paquete, su versión y una descripción breve. Las letras de estado indican:

| Código | Significado |
|---|---|
| `ii` | instalado correctamente |
| `rc` | eliminado pero con archivos de configuración restantes |
| `un` | desconocido / no instalado |

---

### 2.3 Inspeccionar un paquete — `dpkg -s`

```bash
dpkg -s bash
```

![dpkg -s bash](images/Docker_dpkg_3.png)

Muestra el estado detallado del paquete `bash`: versión instalada, arquitectura, dependencias, descripción completa y el mantenedor. Es el equivalente de bajo nivel a `apt-cache show` pero para paquetes ya instalados.

---

### 2.4 Ver archivos de un paquete — `dpkg -L`

```bash
dpkg -L bash | head -20
```

![dpkg -L bash](images/Docker_dpkg_4.png)

Lista todos los archivos que fueron instalados en el sistema como parte del paquete `bash`: el binario principal, páginas de manual, scripts de inicialización, etc. Es útil para localizar dónde se instaló un componente específico.

---

## 3. Diferencias entre apt y dpkg

| Característica | `apt` / `apt-get` | `dpkg` |
|---|---|---|
| Nivel de operación | Alto nivel | Bajo nivel |
| Fuente de paquetes | Repositorios remotos | Archivos `.deb` locales |
| Resolución de dependencias | Automática | Manual |
| Uso típico | Instalar, actualizar, buscar | Inspeccionar, listar, instalar `.deb` directamente |
| Comando de instalación | `apt-get install paquete` | `dpkg -i archivo.deb` |
| Comando de listado | `apt list --installed` | `dpkg -l` |

En la práctica, `apt` llama internamente a `dpkg` para ejecutar la instalación real. El usuario normalmente usa `apt` para las tareas cotidianas y recurre a `dpkg` solo para inspección o instalación manual de archivos `.deb` descargados fuera de los repositorios.

---

## Conclusión

Se demostró el funcionamiento completo del sistema de gestión de paquetes de Ubuntu dentro de un contenedor Docker. Las herramientas `apt` y `dpkg` permiten buscar, instalar, inspeccionar y eliminar software de forma eficiente. La instalación y posterior remoción de `wget` ilustró el ciclo completo de vida de un paquete. Estas herramientas son características distintivas del ecosistema Debian/Ubuntu y su comportamiento dentro de un contenedor es idéntico al de una instalación nativa del sistema operativo.