"""Sinal de vida do servidor MCP.

Bate em `/health`, e nunca em `/mcp`: todo GET sem `Mcp-Session-Id` em `/mcp` abre
uma sessao nova no SDK, inclusive o que responde 406, e ela nunca e encerrada. A
cada 30 s isso somava ~42 KB por checagem e derrubou o container por memoria.
"""

import sys
import urllib.request

try:
    with urllib.request.urlopen("http://127.0.0.1:8080/health", timeout=4) as r:
        vivo = r.status == 200
except Exception:
    vivo = False
sys.exit(0 if vivo else 1)
