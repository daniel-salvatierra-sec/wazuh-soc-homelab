# Wazuh SOC Homelab (notes & custom detection)

Personal **SOC / Blue Team** homelab notes by Daniel Salvatierra (Geneva, Switzerland).

This repository contains **only my custom work**: Cowrie detection rules, active-response script, and a small Gemini-assisted alert helper. It is **not** a fork of the Wazuh product and does **not** redistribute the full Wazuh Docker history.

## Upstream (required to run the SIEM)

Deploy the official stack from:

- [wazuh/wazuh-docker](https://github.com/wazuh/wazuh-docker) (single-node or multi-node)

Then layer the files in this repo on top (rules, active response, optional copilot).

## Lab stack (what I run)

| Component | Role |
|-----------|------|
| Wazuh | SIEM — detection & alerts |
| Cowrie | SSH honeypot |
| Suricata | IDS (traffic) |
| Tailscale | Mesh VPN between nodes |
| Fail2ban / UFW | Host hardening & IP blocks |
| Gemini 2.5 Flash | Optional alert analysis (`scripts/soc_copilot.py`) |

## What's in this repo

```
rules/cowrie_rules.xml     # Custom Wazuh rules (Cowrie / honeypot / botnet patterns)
scripts/firewall-drop.sh   # Active Response helper (UFW deny/delete)
scripts/soc_copilot.py     # Optional Gemini SOC helper (reads local .env)
scripts/.env.example       # Template for GEMINI_API_KEY (never commit real .env)
docs/                      # Lab notes
```

## Detection flow

1. Attacker hits Cowrie (SSH honeypot).
2. Cowrie logs session / commands to JSON.
3. Wazuh agent ships logs to the manager.
4. Custom rules in `rules/cowrie_rules.xml` raise alerts (incl. MITRE mappings where relevant).
5. Optional: `soc_copilot.py` summarizes high-level alerts with Gemini.
6. Active Response can block the source IP via `firewall-drop.sh` + UFW.

## Hardening notes (lab)

- SSH: key-only auth
- UFW default deny
- Fail2ban (long ban / low maxretry)
- Restrict indexer/API to trusted interfaces
- Windows endpoint: firewall block-by-default profiles; SMB signing where applicable

## Attribution & license

- **Wazuh** and **wazuh-docker** are © Wazuh Inc. / contributors — see their repos for license terms.
- Custom rules and scripts in **this** repository are my lab work for portfolio / learning purposes.
- Do not treat commit counts on any older mirror as “my” contribution volume; this clean repo is the portfolio source of truth.

## Security

- Never commit `.env`, API keys, or live passwords.
- Rotate any key that may have been pasted into chat, screenshots, or an old public repo.

## Author

Daniel Salvatierra — Cybersecurity SOC lab, Geneva, Switzerland
