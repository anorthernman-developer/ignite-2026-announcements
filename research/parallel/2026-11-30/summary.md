# Parallel runs, 30 November 2026

Run 5 of the tracker: one Parallel deep research run and one monitor-style sweep, compared with data/announcements.xlsx (159 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (prompt from search-terms section 2, reworked to target product-level "What's new" posts and to exclude the 64 source pages already cited in the data) | `parallel-cli research run --processor pro --text --no-wait`, then a bounded poll. Run id `trun_249f1a154b184817ad725bc56d7fbb86` | Completed at pro (high effort) in 5 minutes 16 seconds. No fallback needed | 6 official product posts not cited before (Purview, Windows 365, Azure Monitor, AKS, Azure Container Apps, Fabric Data Warehouse) | [deep-research-pro.md](deep-research-pro.md), [deep-research-pro.json](deep-research-pro.json) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-11-17`, 5 keyword queries, 20 results | Completed | 20 pages; 2 official pages not cited before (Azure Monitor, Foundry hosted agents) | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Verification fetches | `parallel-cli extract --full-content` of 7 official pages | Completed | Release status checked on each page | verification-fetch-*.json |

A first sweep attempt passed an empty objective because of a scripting error (the keyword queries still ran). It was discarded and rerun with the full monitor query; only the rerun is saved.

The Microsoft Foundry "What's new | Ignite 2026" roundup (devblogs, 24 Nov 2026) was found during verification of the Foundry items and gave 6 rows.

## What was added (30 rows, total now 189)

Each row was checked on the official page named, read on 30 November 2026.

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Azure Monitor | 5 | Agent observability (external agents GA, fleet view public preview, per-agent cost private preview); protected tables, PII redaction and cross-agent debugging; OpenTelemetry onboarding and AKS control plane metrics GA; Azure Observability skills plugin for coding agents; pipeline and data transformation previews | What's new in Azure Monitor at Ignite 2026, 17 Nov 2026 |
| Microsoft Foundry | 6 | Foundry Dev Pack and CLI (azd ai) GA; Managed Compute GA; Insights, multi-turn evaluation and external-agent registration GA; Fleet, Operations and Compliance views; agent controls and guardrails with custom rules; FinOps cost views and controls | What's new in Microsoft Foundry, Ignite 2026, 24 Nov 2026 |
| Microsoft Purview | 2 | Recurring classification refresh (public preview January 2027) and unified classification management; auto-labelling scale (500,000 files a day) GA | Secure the data that fuels AI with Microsoft Purview, 17 Nov 2026 |
| Windows 365 and Windows App | 4 | Monitoring and reporting platform GA in Intune; Reserve licence stacking, Flex Shared snapshot reset and Cloud Apps publishing; Windows App in-session connection experience; Link and Logitech bundle, Webex and Zoom VDI plugins | Windows 365 at Ignite 2026, 17 Nov 2026 |
| Azure Kubernetes Service and Fleet Manager | 7 | Managed GPU node pools GA; confidential VM node pools GA; node auto-provisioning, eviction on freeze and autorepair; managed StandardV2 NAT gateway GA; Fleet Manager cross-cluster networking and safe updates GA; Pod Snapshot and kata sandboxing previews; AKS desktop previews | AKS at Microsoft Ignite 2026, 17 Nov 2026 |
| Azure Container Apps | 4 | Sandboxes GA; Express GA; SRE Agent interactive debugging (preview); Azure Migrate target | What's new in Azure Container Apps at Ignite'26, 17 Nov 2026 |
| Fabric Data Warehouse | 2 | Metadata sync and custom SQL pools GA, on-demand billing preview; Warehouse Clones and Live Query Troubleshooting (limited preview) | Fabric Data Warehouse at Ignite, 17 Nov 2026 |

## Checked and not added

- Purview DLP for Copilot and local agents, and enhanced sensitive information types: already in the data (grounding protection, DLP for agents and enhanced data classification rows).
- Windows 365 admin assistant, Windows MAM, Direct Stream GPU and Windows 365 for Agents items: already in the data.
- AKS Agent Sandbox, Foundry on AKS and Chaos Studio: already in the data.
- Items with no release status on the official page (Azure Monitor Trace Analytics, Fabric Data Warehouse T-SQL enhancements, SQL web experience, CI/CD 2.0, Data Warehouse MCP server) were not added.
- Azure Container Apps regional expansion and Bring Your Own Orchestrator templates: described as changes since Build 2026 rather than Ignite announcements; not added.
- Third-party recaps (InfoQ, TechRepublic, copilot-coaching.de) were not used as sources.

## Status changes

- None found. The deep research run reported no post-24 November status transitions.

## Gaps still open

- Security Copilot: still no Ignite-dated official post found.
- Microsoft Teams (beyond the developer post), Power Automate, Power Pages and Copilot Studio: no further official Ignite posts found.
- Industry solutions beyond Dragon Copilot: none verified.
