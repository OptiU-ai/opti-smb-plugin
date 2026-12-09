# Opti for Small Business: Claude plugin (`opti-smb`)

Claude thinks. Opti decides. This plugin adds Opti's skills, decision library, connector field maps, sector packs
and board templates to Claude. It holds no secrets and no math: every figure comes from the Opti engine at
`https://mcp.smb.optiu.ai/mcp` (sign-in on first use). Opti Connect (`https://connect.smb.optiu.ai/mcp`) is a
read-only connector for open-API systems such as Clover and Shopmonkey.

| Folder | Holds |
|---|---|
| `.claude-plugin/plugin.json`, `.mcp.json` | Manifest and the two MCP servers |
| `skills/` | 16 skills (router, setup, file intake, forecast, decision desks, check-back, brief, explain, boards, guardrails) |
| `commands/` | `/opti`, `/opti-cash`, `/opti-vendors`, `/opti-invoices`, `/opti-decide`, `/opti-ledger`, `/opti-brief`, `/opti-billing` |
| `references/library/` | Decision library D00–D16 (framing only) |
| `references/connectors/` | Field maps from connectors to Opti input types |
| `references/sectors/` | 10 sector overlays |
| `boards/` | 7 board templates (self-contained HTML) |
| `scripts/` | Stdlib-only helpers: `normalize_csv.py`, `weekly_series.py`, `validate_inputs.py` |

Plans: https://smb.optiu.ai/#start · Billing: https://smb.optiu.ai/#billing

Tests: `python -m pytest tests` (needs pytest and PyYAML).

## Install

In Claude Code:

```
/plugin install opti-smb --marketplace OptiU-ai/opti-smb-plugin
```

In Claude (claude.ai, Desktop) for your organization: Settings → Plugins → add marketplace `OptiU-ai/opti-smb-plugin`, then install **opti-smb**. Then type `/opti`.

You need an Opti plan (7 days free): https://smb.optiu.ai
