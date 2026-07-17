# Lab notes

## Purpose

Homelab to practice SOC Analyst / Blue Team skills: honeypot telemetry, custom Wazuh rules, active response, and optional AI-assisted triage.

## How this relates to wazuh-docker

1. Deploy SIEM with the official [wazuh-docker](https://github.com/wazuh/wazuh-docker) single-node (or multi-node) guide.
2. Install Cowrie on a separate host/VM; point a Wazuh agent at its JSON logs.
3. Drop `rules/cowrie_rules.xml` into the manager custom rules path (per Wazuh docs for local rules).
4. Register `scripts/firewall-drop.sh` as an active-response command if you want automatic UFW blocks.
5. Optionally run `scripts/soc_copilot.py` on the manager host with `scripts/.env` containing `GEMINI_API_KEY`.

## Portfolio honesty

The previous public repo named `Wazuh-SOC-Lab` contained the full upstream git history of wazuh-docker (~2000+ commits by Wazuh contributors) plus a small number of my commits. That layout is misleading for recruiters. **This repository replaces it** as the clean portfolio artifact.
