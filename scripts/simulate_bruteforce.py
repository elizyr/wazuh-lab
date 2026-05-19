"""
simulate_bruteforce.py
Simula tentativas de login SSH falhas em ambiente LOCAL para disparar
as regras customizadas do Wazuh (apenas para fins de laboratório).

⚠️  USE SOMENTE EM AMBIENTE DE LAB CONTROLADO.

Uso:
    python simulate_bruteforce.py --host 192.168.56.101 --attempts 6

Requisitos:
    pip install paramiko
"""

import argparse
import time
import paramiko


def simulate_failed_logins(host: str, port: int, attempts: int, delay: float):
    print(f"\n[LAB] Simulando {attempts} tentativas de login falhas em {host}:{port}")
    print("[LAB] Objetivo: disparar regra Wazuh ID 100001 (brute force SSH)\n")

    for i in range(1, attempts + 1):
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(
                hostname=host,
                port=port,
                username="root",
                password=f"senha_errada_{i}",
                timeout=3
            )
        except paramiko.AuthenticationException:
            print(f"  [{i}/{attempts}] Falha de autenticação (esperado)")
        except Exception as e:
            print(f"  [{i}/{attempts}] Erro de conexão: {e}")
        finally:
            client.close()
        time.sleep(delay)

    print(f"\n[LAB] Concluído. Verifique os alertas no dashboard Wazuh.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulador de brute force SSH — Wazuh Lab")
    parser.add_argument("--host",     default="192.168.56.101", help="IP do agente alvo")
    parser.add_argument("--port",     type=int, default=22,     help="Porta SSH")
    parser.add_argument("--attempts", type=int, default=6,      help="Número de tentativas")
    parser.add_argument("--delay",    type=float, default=5.0,  help="Segundos entre tentativas")
    args = parser.parse_args()

    simulate_failed_logins(args.host, args.port, args.attempts, args.delay)
