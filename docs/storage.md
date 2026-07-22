# Almacenamiento redundante

## Por qué

Un disco individual va a fallar tarde o temprano — no es una posibilidad remota, es una cuestión
de tiempo. El diseño acá parte de esa premisa: ningún dato importante debería depender de un solo
disco, un solo backup, o un solo lugar físico.

Esta pieza está basada en experiencia real: armé y mantuve un servidor de almacenamiento
centralizado y redundante para proteger datos ante fallas de disco individuales. Lo que sigue es
el mismo diseño, generalizado.

## Regla 3-2-1

- **3** copias de cualquier dato que importe (el original + 2 copias).
- **2** medios/dispositivos físicos distintos (no dos particiones del mismo disco).
- **1** copia fuera del sitio (otro lugar físico, o al menos otro dominio de falla — ej. un
  proveedor de object storage barato solo para el backup frío).

## Capas

```
Datos en caliente (uso diario)
        │
        ▼
Array redundante local (RAID 1/5/10 según el caso)
   · tolera la falla de 1 disco sin perder datos
   · no reemplaza al backup — solo evita downtime inmediato
        │
        ▼
Snapshots periódicos (ej. cada 6h, retención de 7 días)
   · protegen contra "me borré algo sin querer", no contra falla de hardware
        │
        ▼
Backup frío fuera del sitio (semanal)
   · última línea de defensa: falla del array + corrupción de snapshots
```

## Qué se monitorea de esta capa

- **SMART status** de cada disco físico (señales de falla temprana antes de que el disco muera
  del todo).
- **% de uso** del array (alertar antes de llegar al 90%, no cuando ya está lleno).
- **Éxito/fallo del último snapshot y del último backup frío** — un backup que "corre" pero falla
  silenciosamente es peor que no tener backup, porque da falsa confianza.

Ver [`examples/healthcheck/checks.yaml`](../examples/healthcheck/checks.yaml) para cómo se
declaran estos chequeos, y [`monitoring.md`](monitoring.md) para cómo se evalúan y alertan.

## Nota de alcance

Este documento describe el diseño y las decisiones — no incluye scripts de gestión de RAID/ZFS
reales, porque son específicos del sistema de archivos y del hardware elegido en cada caso. El
`docker-compose.yml` de ejemplo sí incluye un exporter de métricas de storage ilustrativo, para
mostrar cómo esos números llegarían a la capa de monitoreo.
