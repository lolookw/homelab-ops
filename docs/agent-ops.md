# Orquestación de agentes de IA sobre infraestructura propia

## Por qué

Usar un agente de IA (como Claude Code) para administrar infraestructura real es distinto de
usarlo para escribir código: acá las acciones tienen efectos secundarios en un sistema que corre
de verdad. El diseño de esta pieza parte de una pregunta simple: **¿qué puede hacer el agente, y
cómo queda registro de qué hizo?** — no "el agente tiene una terminal, que haga lo que necesite".

## El patrón: skills acotadas, no acceso irrestricto

Una **skill** es un script con:
- un nombre y una descripción de cuándo se usa (para que el agente sepa cuándo aplica),
- un contrato de entrada (argumentos explícitos, no lenguaje libre interpretado por el agente),
- una salida estructurada (para que el agente pueda confirmar qué pasó, no adivinar),
- y, si corresponde, una nota de qué **no** hace (para evitar que el agente asuma capacidades que
  no tiene).

Ejemplo en [`examples/agent-skills/SKILL.md`](../examples/agent-skills/SKILL.md).

## Ejemplo de catálogo de skills para este homelab

| Skill | Qué hace | Qué NO hace |
|---|---|---|
| `check-disk-space` | Reporta uso de disco del array de storage | No libera espacio automáticamente |
| `restart-service` | Reinicia un servicio conocido de una lista fija | No acepta nombres de servicio arbitrarios |
| `run-backup-now` | Dispara un backup fuera de horario | No cambia la configuración del backup |
| `summarize-alerts` | Junta las alertas de las últimas N horas en un resumen legible | No silencia ni resuelve alertas |

La idea detrás de la tabla: cada skill es **específica y auditable**. Si mañana hace falta una
capacidad nueva, se agrega una skill nueva con su propio contrato — no se amplía el alcance de una
skill existente para que "haga un poco más".

## Registro y auditoría

Cada vez que se ejecuta una skill, queda un log con: qué skill, con qué argumentos, cuándo, y el
resultado. Esto es lo que permite que "un agente administra el servidor" sea una frase razonable
en vez de un riesgo — todo lo que el agente hizo es reconstruible después.

## Este mismo repo es un ejemplo del patrón

Dicho sea de paso: la forma en que está armado este documento — un agente de IA leyendo contexto
real (sin exponerlo), diseñando una arquitectura genericizada y documentándola con criterio propio
— es en sí misma una instancia del "ángulo (d)" que describe. No es un ejercicio teórico separado
de cómo trabajo con estas herramientas.
