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

Nothing in this plugin runs on your computer: it is skills, commands, reference files, board templates and two remote
MCP servers.

## What data it sends, and to whom

| Sent to | What | Never sent |
|---|---|---|
| Opti engine, `mcp.smb.optiu.ai` (OptiU, hosted on Microsoft Azure, US) | Figures Claude reads from your connectors or files when you ask a question: cash balance, open bills and invoices (amount, due date, terms, and the vendor or customer name if Claude sends it), payroll **totals**, weekly sales, item and channel totals, your profile (business name, sector, currency, cash floor) and the decisions you approve | Bank or card numbers, logins, tax IDs, any one person's pay, health data. Vendor and customer names you share stay in your Opti book, are shown only on your boards (and on a board you choose to share), and are never logged or used for anything else; each also gets a hashed reference as its stable key. The engine refuses these fields (`DISALLOWED_FIELD`) |
| Opti Connect, `connect.smb.optiu.ai` (only if you connect Clover, Shopmonkey or similar) | Read-only access token for that system, stored encrypted per business; returns daily sales, items, labour hours, bills, invoices and bank lines | It never writes to those systems and never moves money |
| Your email (sign-in) | Your email address, for the sign-in link and the weekly brief | |

Your connectors (QuickBooks, Xero, Stripe, Square and others) are read by Claude with your own sign-in; Opti never
receives those credentials. Privacy policy: https://smb.optiu.ai/privacy

Plans: https://smb.optiu.ai/#start · Billing: https://smb.optiu.ai/#billing


## Install

In Claude Code:

```
/plugin install opti-smb --marketplace OptiU-ai/opti-smb-plugin
```

In Claude (claude.ai, Desktop): open **Plugins** in the left sidebar → **Add** → **Add marketplace** → `OptiU-ai/opti-smb-plugin`, then install **opti-smb**. Then type `/opti`.

Already installed? Get the new version: in Claude Code `/plugin marketplace update optiu`, then `/reload-plugins`; in Claude, open the marketplace under Plugins and choose **Check for updates** (or turn on **Sync automatically**).

You need an Opti plan (7 days free): https://smb.optiu.ai
