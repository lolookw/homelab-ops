# homelab-ops

**🧪 Vidriera de arquitectura — no es un servicio desplegado.** Ver [por qué](#por-qué-es-una-vidriera-y-no-un-servicio-desplegado).

Diseño y documentación de una plataforma de operaciones para un homelab: almacenamiento
redundante, automatización con cron y bots de mensajería, monitoreo con alertas, y un agente de
IA que administra todo lo anterior. Cuatro piezas que en la práctica suelen vivir como scripts
sueltos y mal documentados — acá están unificadas en un solo diseño, con la arquitectura, las
decisiones y los trade-offs explicados como si fuera a entrar en producción.

---

## Por qué este proyecto

El resto del portfolio (la serie Libertadores: dataset → modelo → API → dashboard) muestra el
ángulo de datos. Este repo cubre lo que faltaba: el ángulo **IT/sysadmin y de operación de
infraestructura**, que en la práctica ya vengo trabajando (armé y mantengo un homelab real), pero
nunca documenté como un proyecto de portfolio.

| Área | Qué muestra |
|---|---|
| **Almacenamiento** | Diseño de redundancia (RAID, snapshots, backups 3-2-1) para no perder datos ante una falla de disco. |
| **Automatización** | Orquestación de tareas programadas (cron) y notificación vía bot de mensajería, con manejo de errores y logs. |
| **Monitoreo** | Chequeos de salud declarativos y alertas con umbrales, en vez de "mirar la consola cada tanto". |
| **Agentes de IA** | Cómo un agente (Claude Code) puede operar infraestructura real a través de "skills" acotadas y auditables, en vez de acceso irrestricto. |

---

## Por qué es una vidriera y no un servicio desplegado

A diferencia de la serie Libertadores (que sí corre en producción, gratis, en Render/Streamlit
Cloud), este repo **documenta un diseño en vez de desplegarlo**, por dos razones concretas:

1. **El caso de uso real vive en mi propio servidor personal** (un homelab con datos, tokens y
   endpoints reales) — no tiene sentido ni es seguro exponer eso públicamente. Lo que hay acá es
   el mismo patrón de diseño, con nombres de host, IPs, tokens y datos **genéricos/ficticios**.
2. El objetivo es mostrar **criterio de arquitectura y de documentación técnica** — cómo se
   diseña, qué decisiones se toman y por qué — más que un botón de "andá a verlo andar". Los
   `examples/` de este repo son snippets ilustrativos y legibles, no un sistema instalable.

Si en algún momento este diseño se vuelve un servicio real y desplegable, este README se va a
actualizar para reflejarlo — misma política de honestidad que el resto del portfolio (por
ejemplo, la nota sobre el free tier de Render que se duerme).

---

## Qué muestra cada pieza

| Pieza | Documento | Resumen |
|---|---|---|
| Arquitectura general | [`docs/architecture.md`](docs/architecture.md) | Cómo se conectan las 4 piezas entre sí. |
| Almacenamiento | [`docs/storage.md`](docs/storage.md) | Diseño de redundancia y backups. |
| Automatización | [`docs/automation.md`](docs/automation.md) | Cron + bot de notificaciones. |
| Monitoreo | [`docs/monitoring.md`](docs/monitoring.md) | Health checks declarativos + alertas. |
| Agentes de IA | [`docs/agent-ops.md`](docs/agent-ops.md) | Un agente operando el homelab vía "skills". |

---

## Arquitectura (vista rápida)

```
                        ┌─────────────────────────┐
                        │   Agente de IA (skills) │
                        │   docs/agent-ops.md      │
                        └────────────┬────────────┘
                                     │ opera vía comandos acotados
                                     ▼
        ┌───────────────────────────────────────────────────┐
        │                    Homelab (host)                  │
        │                                                     │
        │   ┌───────────────┐   ┌────────────────────────┐   │
        │   │  Storage       │   │  Automatización         │   │
        │   │  RAID/snapshots│   │  cron + bot notify       │   │
        │   │  docs/storage  │   │  docs/automation         │   │
        │   └───────┬───────┘   └────────────┬────────────┘   │
        │           │                         │                │
        │           ▼                         ▼                │
        │   ┌─────────────────────────────────────────────┐   │
        │   │              Monitoreo y alertas              │   │
        │   │  healthcheck/checks.yaml → notify.py           │   │
        │   │  docs/monitoring.md                            │   │
        │   └─────────────────────────────────────────────┘   │
        └───────────────────────────────────────────────────┘
```

Detalle completo en [`docs/architecture.md`](docs/architecture.md).

---

## Estructura del repo

```
homelab-ops/
├── README.md                    # este archivo
├── LICENSE
├── docs/
│   ├── architecture.md          # diagrama general y cómo se conectan las piezas
│   ├── storage.md                # NAS / almacenamiento redundante
│   ├── automation.md             # cron + bot de notificaciones
│   ├── monitoring.md             # health checks y alertas
│   └── agent-ops.md              # agente de IA operando el homelab
└── examples/
    ├── docker-compose.yml        # stack ilustrativo (exporter de storage + monitoreo)
    ├── crontab.example           # cron genericizado
    ├── healthcheck/
    │   └── checks.yaml            # servicios a chequear (declarativo)
    ├── alert-bot/
    │   └── notify.py               # notificador ilustrativo (token vía env var)
    └── agent-skills/
        └── SKILL.md                # ejemplo de "skill" acotada para un agente
```

Los archivos bajo `examples/` son **snippets ilustrativos**, pensados para leerse — no forman un
sistema instalable ni están testeados end-to-end (ver [arriba](#por-qué-es-una-vidriera-y-no-un-servicio-desplegado)).

---

## Stack

Bash · Python · cron · Docker Compose (ilustrativo) · YAML · Markdown

## Licencia

MIT
