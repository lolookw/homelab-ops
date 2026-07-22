# Arquitectura general

Este documento describe cómo se conectan las 4 piezas del diseño. Ninguna pieza depende de un
proveedor cloud: todo corre sobre un único host físico (el "homelab"), con la idea de que sea
reproducible en cualquier máquina Linux modesta (ej. una mini-PC o un servidor casero).

## Las 4 piezas y su relación

```
                        ┌─────────────────────────┐
                        │   Agente de IA (skills) │
                        └────────────┬────────────┘
                                     │ opera vía comandos acotados (docs/agent-ops.md)
                                     ▼
        ┌───────────────────────────────────────────────────┐
        │                    Homelab (host)                  │
        │                                                     │
        │   ┌───────────────┐   ┌────────────────────────┐   │
        │   │  Storage       │   │  Automatización         │   │
        │   │  (docs/storage)│   │  (docs/automation)       │   │
        │   └───────┬───────┘   └────────────┬────────────┘   │
        │           │  archivos/backups       │  ejecuta jobs  │
        │           ▼                         ▼                │
        │   ┌─────────────────────────────────────────────┐   │
        │   │   Monitoreo y alertas (docs/monitoring)        │   │
        │   │   chequea storage + jobs, notifica fallas      │   │
        │   └─────────────────────────────────────────────┘   │
        └───────────────────────────────────────────────────┘
```

## Principio de diseño: capas independientes, observables entre sí

Cada pieza puede existir sin las otras tres — el storage funciona sin el bot de automatización, la
automatización no depende del agente de IA — pero todas exponen un **estado consultable** (un
archivo de log, un exit code, un endpoint de health check) para que la capa de monitoreo pueda
observarlas sin acoplarse a su implementación interna. Es el mismo principio que ya se aplicó en
la serie Libertadores (dashboard → API → datos: cada capa solo conoce el contrato de la anterior,
nunca su implementación).

## Por qué el agente de IA entra por "skills" y no con acceso irrestricto

El agente no tiene una sesión de shell abierta contra todo el host. Opera a través de **skills**
acotadas — scripts puntuales con un contrato de entrada/salida bien definido (ver
[`examples/agent-skills/SKILL.md`](../examples/agent-skills/SKILL.md)) — de forma que:

- cada acción que el agente puede tomar es auditable (queda un log de qué skill se ejecutó, con
  qué argumentos);
- el radio de acción está limitado al conjunto de skills instaladas, no a "lo que se le ocurra";
- agregar una capacidad nueva es agregar una skill nueva, no ampliar permisos genéricos.

## Flujo típico de una alerta

1. Un cron job corre una tarea (backup, chequeo de espacio en disco, sincronización).
2. Si falla o supera un umbral, `healthcheck/checks.yaml` lo detecta en el siguiente ciclo de
   chequeo.
3. `alert-bot/notify.py` arma el mensaje y lo manda al canal de notificaciones configurado.
4. Opcionalmente, el agente de IA puede tomar una skill de diagnóstico o remediación acotada
   (ej. "liberar espacio en disco viejo", nunca "borrar lo que consideres necesario").

Ver el detalle de cada capa en [`storage.md`](storage.md), [`automation.md`](automation.md),
[`monitoring.md`](monitoring.md) y [`agent-ops.md`](agent-ops.md).
