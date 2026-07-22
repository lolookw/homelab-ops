# Skill: check-disk-space

Ejemplo ilustrativo de una "skill" acotada para un agente de IA — ver `docs/agent-ops.md` para el
patrón completo.

## Cuándo se usa

El agente invoca esta skill cuando el usuario pregunta por el estado del almacenamiento del
homelab, o cuando la capa de monitoreo reporta una alerta de tipo `disk_usage` y el agente necesita
más detalle antes de resumirla.

## Contrato de entrada

```
check-disk-space.sh [--target PATH] [--json]
```

- `--target PATH`: punto de montaje a chequear. Default: todos los declarados en
  `examples/healthcheck/checks.yaml`.
- `--json`: salida en JSON en vez de texto legible (para que el agente la parsee sin ambigüedad).

## Contrato de salida

```json
{
  "target": "/mnt/storage",
  "used_pct": 78,
  "warn_pct": 80,
  "crit_pct": 90,
  "status": "ok"
}
```

`status` es siempre uno de `ok`, `warning`, `critical` — nunca texto libre, para que el agente no
tenga que interpretar prosa para decidir una acción.

## Qué NO hace esta skill

- No borra archivos ni libera espacio — solo reporta.
- No cambia umbrales de alerta — eso vive en `checks.yaml` y se edita a mano.
- No dispara notificaciones — eso es responsabilidad de `alert-bot/notify.py`, invocado por la
  capa de monitoreo, no por esta skill.

## Por qué existe esta separación

Si el agente necesitara "liberar espacio", esa sería **otra skill separada** (ej.
`cleanup-old-snapshots`), con su propio contrato y sus propias restricciones explícitas (ej. "solo
borra snapshots con más de N días, nunca el más reciente"). Mezclar "reportar" y "actuar" en una
sola skill hace más difícil auditar qué hizo el agente y por qué.
