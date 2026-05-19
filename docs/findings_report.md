# Relatório de Findings — Wazuh Lab

**Data:** 2026  
**Ambiente:** VirtualBox — Ubuntu 22.04 + Windows 10  
**Ferramenta:** Wazuh 4.x  

---

## 1. Resumo Executivo

Durante o laboratório foram identificados 3 cenários de risco simulados em ambiente controlado.
As regras customizadas criadas detectaram corretamente todos os eventos esperados.

---

## 2. Findings

### Finding 01 — Brute Force SSH
| Campo | Detalhe |
|---|---|
| **Severidade** | Alta |
| **Regra Wazuh** | ID 100001 |
| **Descrição** | 6 tentativas de login SSH falhas em menos de 2 minutos |
| **Agente** | Ubuntu 22.04 (192.168.56.101) |
| **MITRE ATT&CK** | T1110 — Brute Force |

**Recomendação:** Bloquear IP após 3 tentativas com `fail2ban`. Desabilitar autenticação por senha SSH e usar apenas chave pública.

---

### Finding 02 — Login fora do horário comercial
| Campo | Detalhe |
|---|---|
| **Severidade** | Média |
| **Regra Wazuh** | ID 100003 |
| **Descrição** | Login SSH bem-sucedido às 23:14 |
| **Agente** | Ubuntu 22.04 |
| **MITRE ATT&CK** | T1078 — Valid Accounts |

**Recomendação:** Implementar política de acesso por horário. Notificar equipe de segurança para validação manual.

---

### Finding 03 — Shell privilegiado via sudo
| Campo | Detalhe |
|---|---|
| **Severidade** | Alta |
| **Regra Wazuh** | ID 100004 |
| **Descrição** | Execução de `/bin/bash` via sudo por usuário não-root |
| **Agente** | Ubuntu 22.04 |
| **MITRE ATT&CK** | T1548.003 — Sudo and Sudo Caching |

**Recomendação:** Revisar sudoers e restringir comandos permitidos. Monitorar execuções de shell interativo.

---

## 3. Conclusão

As regras customizadas foram validadas com sucesso. O ambiente Wazuh demonstrou capacidade de detectar os principais vetores de ataque simulados, com alertas gerados em tempo real no dashboard.
