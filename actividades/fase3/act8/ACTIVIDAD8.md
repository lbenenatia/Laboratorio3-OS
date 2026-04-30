# Actividad 8 - Selección de Sistemas Operativos

---

## Lista

* **Para aprender y experimentar** — Ubuntu o Debian son la mejor opción. Tienen apt, bash, y toda la documentación que se puede necesitar. La mayoría de los tutoriales en internet asumen un entorno Debian-based.
* **Para producción y microservicios** — Alpine es el estándar de la industria. Sus ~7 MB reducen drásticamente el tiempo de descarga, el espacio en disco y la superficie de ataque. Casi todas las imágenes oficiales de Docker Hub tienen una variante :alpine.
* **Para entornos corporativos o universitarios con tecnología Red Hat** — CentOS Stream o Fedora tienen sentido, ya que el ecosistema RPM/DNF (Red Hat Package Manager/Dandified YUM) es el que se usa en RHEL, que domina en servidores empresariales.
* **Para casos extremos o sistemas embebidos** — BusyBox con su único binario de 1 MB es imbatible en minimalismo, aunque sacrifica comodidad de desarrollo.