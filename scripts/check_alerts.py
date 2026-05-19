"""
check_alerts.py
Consulta os alertas recentes do Wazuh via API REST e exibe um resumo.

Uso:
    python check_alerts.py

Requisitos:
    pip install requests
"""

import requests
import json
from datetime import datetime
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ── Configuração ──────────────────────────────────────────
WAZUH_HOST = "https://localhost:55000"
USERNAME   = "wazuh"
PASSWORD   = "wazuh"          # Altere para sua senha
VERIFY_SSL = False             # True em produção


def get_token():
    """Autentica e retorna o JWT token."""
    url = f"{WAZUH_HOST}/security/user/authenticate"
    response = requests.post(url, auth=(USERNAME, PASSWORD), verify=VERIFY_SSL)
    response.raise_for_status()
    return response.json()["data"]["token"]


def get_alerts(token, limit=20, min_level=7):
    """Busca alertas com nível >= min_level."""
    url = f"{WAZUH_HOST}/alerts"
    headers = {"Authorization": f"Bearer {token}"}
    params  = {"limit": limit, "sort": "-timestamp", "level": f">={min_level}"}
    response = requests.get(url, headers=headers, params=params, verify=VERIFY_SSL)
    response.raise_for_status()
    return response.json()["data"]["affected_items"]


def print_summary(alerts):
    """Exibe resumo dos alertas no terminal."""
    print("\n" + "="*60)
    print(f"  WAZUH — Alertas Recentes  ({datetime.now().strftime('%d/%m/%Y %H:%M')})")
    print("="*60)

    if not alerts:
        print("  Nenhum alerta encontrado.")
        return

    for alert in alerts:
        level     = alert.get("rule", {}).get("level", "?")
        desc      = alert.get("rule", {}).get("description", "sem descrição")
        agent     = alert.get("agent", {}).get("name", "desconhecido")
        timestamp = alert.get("timestamp", "")[:19].replace("T", " ")
        print(f"\n  [{timestamp}] Nível {level} — {agent}")
        print(f"  → {desc}")

    print("\n" + "="*60)
    print(f"  Total: {len(alerts)} alertas | Nível mínimo: 7")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        print("Conectando ao Wazuh Manager...")
        token  = get_token()
        alerts = get_alerts(token)
        print_summary(alerts)
    except requests.exceptions.ConnectionError:
        print("Erro: Não foi possível conectar ao Wazuh Manager.")
        print("Verifique se o serviço está rodando e o host está correto.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
