# Monitoreo y alertas

## Por qué

"Mirar la consola cada tanto" no escala y no avisa a tiempo. La alternativa acá es declarativa:
una lista de qué chequear y con qué umbral, evaluada periódicamente, que solo genera ruido cuando
hay algo real que atender.

## Chequeos declarativos, no scripts ad-hoc

En vez de un script distinto por cada cosa a monitorear, los chequeos se declaran como datos
(ver [`examples/healthcheck/checks.yaml`](../examples/healthcheck/checks.yaml)):

```yaml
checks:
  - name: storage-array
    type: disk_usage
    target: /mnt/storage
    warn_pct: 80
    crit_pct: 90

  - name: backup-job
    type: last_success
    target: weekly-backup
    max_age_hours: 168   # 7 días

  - name: web-service
    type: http
    target: http://svc.local/health
    timeout_seconds: 5
```

Un único runner lee esta lista, ejecuta el tipo de chequeo correspondiente (`disk_usage`,
`last_success`, `http`, etc.) y compara contra los umbrales — agregar un chequeo nuevo es agregar
una entrada al YAML, no escribir un script nuevo.

## Niveles de alerta

| Nivel | Cuándo | Acción |
|---|---|---|
| `info` | Cambios esperables (ej. terminó un backup) | Se loguea, no siempre se notifica |
| `warning` | Se cruzó el umbral de atención (ej. 80% de disco) | Notificación, sin urgencia |
| `error` | Se cruzó el umbral crítico o un chequeo falló (ej. backup no corrió en 7 días) | Notificación inmediata |

## Por qué está separado de la automatización

Esta capa **lee** el estado que dejan los jobs de `automation.md` (logs, exit codes, timestamps de
última corrida exitosa) pero no los ejecuta ni los conoce en detalle — el acoplamiento es
unidireccional. Esto significa que se puede agregar un chequeo nuevo (ej. monitorear un servicio
que no es un cron job, como `web-service` en el ejemplo de arriba) sin tocar nada de la capa de
automatización.

## Origen de este diseño

El caso de uso real que dio origen a este patrón fue un bot que reporta el estado de un
seguimiento personal (un chequeo periódico con alertas por umbral) — acá está generalizado a
cualquier métrica monitoreable de un homelab, sin atarlo a ese caso puntual.
