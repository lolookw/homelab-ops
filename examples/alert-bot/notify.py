"""Notificador ilustrativo — ver docs/automation.md.

Snippet de referencia, no un paquete instalable: muestra el contrato
(nivel + mensaje -> notificación) sin acoplarse a un proveedor de mensajería
en particular. Las credenciales SIEMPRE se leen de variables de entorno,
nunca hardcodeadas en el código ni commiteadas en el repo.
"""

import os
import sys
import urllib.request
import urllib.parse

BOT_TOKEN = os.environ.get("NOTIFY_BOT_TOKEN")
CHAT_ID = os.environ.get("NOTIFY_CHAT_ID")

LEVEL_PREFIX = {
    "info": "ℹ️",
    "warning": "⚠️",
    "error": "🔴",
}


def send(level: str, message: str) -> bool:
    """Manda una notificación. Devuelve True si se envió, False si no había
    credenciales configuradas (falla silenciosa a propósito: un fallo acá no
    debería tumbar el job que está reportando el problema real)."""
    if not BOT_TOKEN or not CHAT_ID:
        print(f"[notify] sin credenciales configuradas, se omite envío: {message}", file=sys.stderr)
        return False

    prefix = LEVEL_PREFIX.get(level, "")
    text = f"{prefix} {message}".strip()

    url = f"https://api.example-messaging-provider.com/bot{BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": text}).encode()

    try:
        with urllib.request.urlopen(url, data=data, timeout=5) as resp:
            return resp.status == 200
    except Exception as exc:  # noqa: BLE001 — este módulo solo reporta, no propaga
        print(f"[notify] fallo al enviar: {exc}", file=sys.stderr)
        return False


if __name__ == "__main__":
    # Uso manual de ejemplo: python notify.py warning "espacio en disco al 85%"
    if len(sys.argv) != 3:
        print("uso: notify.py <info|warning|error> <mensaje>", file=sys.stderr)
        sys.exit(1)
    send(level=sys.argv[1], message=sys.argv[2])
