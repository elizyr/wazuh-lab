# 🛡️ Wazuh Lab — Monitoramento de Rede

Laboratório de monitoramento de segurança utilizando Wazuh SIEM em ambiente virtualizado com agentes Linux e Windows.

## 📋 Sobre o Projeto

Este projeto simula um ambiente corporativo com monitoramento contínuo de eventos de segurança, detecção de comportamentos suspeitos e correlação de alertas via dashboard Wazuh.

## 🎯 Objetivos

- Configurar agentes Wazuh em máquinas Linux e Windows
- Criar regras customizadas para detecção de tentativas de login suspeitas
- Analisar alertas e correlacionar eventos no dashboard
- Documentar findings com recomendações de mitigação

## 🧰 Tecnologias

- **Wazuh** 4.x — SIEM e XDR
- **Linux** (Ubuntu 22.04) — agente monitorado
- **Windows 10** — agente monitorado
- **VirtualBox** — ambiente virtualizado
- **Python** 3.x — scripts auxiliares

## 🗂️ Estrutura do Repositório

```
wazuh-lab/
├── README.md
├── rules/
│   └── custom_rules.xml        # Regras customizadas Wazuh
├── scripts/
│   ├── check_alerts.py         # Consulta alertas via API Wazuh
│   └── simulate_bruteforce.py  # Simula tentativas de login (ambiente local)
└── docs/
    └── findings_report.md      # Relatório de findings
```

## ⚙️ Como Reproduzir

### Pré-requisitos
- VirtualBox instalado
- Wazuh Manager configurado (servidor ou OVA oficial)
- Python 3.x

### Passos

1. Instalar Wazuh Manager no servidor:
```bash
curl -sO https://packages.wazuh.com/4.7/wazuh-install.sh
sudo bash wazuh-install.sh -a
```

2. Instalar agente Linux:
```bash
curl -sO https://packages.wazuh.com/4.7/wazuh-agent_4.7.0-1_amd64.deb
sudo dpkg -i wazuh-agent_4.7.0-1_amd64.deb
sudo systemctl start wazuh-agent
```

3. Adicionar regras customizadas:
```bash
sudo cp rules/custom_rules.xml /var/ossec/etc/rules/
sudo systemctl restart wazuh-manager
```

4. Executar script de verificação de alertas:
```bash
pip install requests
python scripts/check_alerts.py
```

## 📌 Resultados

| Cenário | Regra Disparada | Severidade |
|---|---|---|
| 5 tentativas de login SSH falhas | Brute force detectado | Alta |
| Login fora do horário comercial | Acesso suspeito | Média |
| Novo processo executado como root | Escalonamento de privilégio | Alta |

## 📄 Relatório

Veja o relatório completo de findings em [`docs/findings_report.md`](docs/findings_report.md).
