# Automatización: cron + notificaciones

## Por qué

Un homelab tiene tareas repetitivas (backups, chequeos, reportes) que no deberían depender de que
alguien se acuerde de correrlas a mano. La automatización acá tiene dos partes: **programar** las
tareas (cron) y **avisar** cuando algo pasa (bot de notificaciones) — sin que "avisar" signifique
un mensaje distinto cada vez que corre.

## Diseño de los jobs

Cada tarea programada sigue el mismo patrón:

1. Un script hace **una cosa concreta** (backup, reporte, chequeo) y termina con un exit code
   claro (`0` éxito, no-cero con motivo en stderr).
2. Un wrapper de cron invoca ese script con un entorno explícito (no hereda variables de una
   sesión interactiva — cron no tiene `$PATH` completo por default, hay que declararlo).
3. Si el script falla, el wrapper dispara la notificación con el mensaje de error, no solo un
   "algo salió mal" genérico.

Ejemplo genericizado de crontab en [`examples/crontab.example`](../examples/crontab.example).

## Gotcha real (vale la pena documentarlo)

En Ubuntu Server 24.04 me encontré con que los cron jobs de un usuario con contraseña bloqueada
(`passwd -S` muestra `L`) **no corren en absoluto** — `pam_loginuid.so` los silencia sin dejar
rastro obvio en los logs. La opción que terminé usando fue correr esos jobs puntuales como `root`
en `/etc/cron.d/`, en vez de en el crontab del usuario de servicio. No es la solución "más linda",
pero es la que efectivamente funciona en esa versión de Ubuntu, y es el tipo de cosa que solo se
aprende debuggeando un cron que "debería" correr y no corre.

## Notificaciones

El bot de notificaciones (`examples/alert-bot/notify.py`) es intencionalmente simple: recibe un
mensaje y un nivel (`info` / `warning` / `error`), y lo manda a un canal configurado por variable
de entorno — nunca hardcodeado. La lógica de **cuándo** notificar vive en la capa de monitoreo
(ver [`monitoring.md`](monitoring.md)), no acá: este módulo solo sabe "mandar mensajes", no
"decidir si algo está mal".

```python
# uso típico desde otro script
from notify import send

send(level="error", message="Backup semanal falló: espacio insuficiente en destino")
```

## Por qué no un scheduler más sofisticado (Airflow, Celery, etc.)

Para el tamaño de un homelab, un scheduler completo es sobre-ingeniería: agrega un servicio más
para monitorear, una base de datos de metadata, y una curva de aprendizaje que no se justifica
para 5-10 jobs periódicos. `cron` + scripts con exit codes claros + un notificador simple cubre el
caso de uso real sin la complejidad operativa extra.
