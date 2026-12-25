"""O healthcheck não pode abrir sessão MCP: sessão aberta por GET nunca é encerrada."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from starlette.testclient import TestClient

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ.parent / "agent"))

import server  # noqa: E402


def test_a_rota_do_healthcheck_responde_sem_abrir_sessao():
    texto = (RAIZ / "healthcheck.py").read_text("utf-8")
    alvo = re.search(r'urlopen\("http://127\.0\.0\.1:8080(/[^"]*)"', texto)
    assert alvo is not None

    with TestClient(server.app, base_url="http://127.0.0.1:8080") as cliente:
        for _ in range(5):
            assert cliente.get(alvo.group(1)).status_code == 200
        assert server.servidor.session_manager._server_instances == {}
