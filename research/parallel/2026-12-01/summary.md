# Parallel runs, 1 December 2026

Run 6 of the tracker: one Parallel deep research run and one monitor-style sweep, compared with data/announcements.xlsx (189 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (prompt from search-terms section 2 in the run 5 form: targets product-level "What's new" posts and status changes since 30 November, and excludes the 71 source pages already cited in the data) | `parallel-cli research run --processor pro --text --no-wait`, then a bounded poll. Run id `trun_249f1a154b184817a8a4c7066ac2bda3` | Completed at pro (high effort) in 6 minutes 46 seconds. No fallback needed | 2 confirmed new items (Azure DocumentDB Ignite post, GitHub Copilot activity in Agent 365), 2 overlap-sensitive Foundry posts, and a pointer to the November Copilot roundup. No status changes after 30 November | [deep-research-pro.md](deep-research-pro.md), [deep-research-pro.json](deep-research-pro.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-11-17`, 6 keyword queries, 20 results | Completed | 20 pages; none gave new announcements | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Verification fetches | `parallel-cli extract --full-content` of 8 official pages | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (13 rows, total now 202)

Each row was checked on the official page named, read on 1 December 2026. Eight rows are Ignite announcements; five are marked adjacent because they come from the November Copilot feature roundup rather than the Ignite stage.

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Microsoft Agent 365 | 1 | Stream GitHub Copilot activity into Agent 365 (available now, GitHub Enterprise Cloud with Enterprise Managed Users) | GitHub changelog, 17 Nov 2026 |
| Azure DocumentDB | 2 | Full-text search (public preview); query from any node GA and fine-grained RBAC (public preview) | What's new in Azure DocumentDB at Microsoft Ignite 2026, 17 Nov 2026 |
| Microsoft Foundry | 1 | Hosted agent network egress controls, resilient execution and idle timeout GA; Temporal integration planned for early 2027 | Hosted agents in Foundry Agent Service at Ignite 2026, 18 Nov 2026 |
| Microsoft Perception | 2 | SOC agent updates (Triage Agent coverage, third-party signals, threat intelligence); web app pen testing, MDASH, AI Readiness Initiatives, APIs and MCP, cost dashboards (release stage per feature not stated) | What's new with Microsoft Perception at Ignite 2026, 17 Nov 2026 |
| Copilot Cowork | 1 | Generally available in GCC from 18 Nov 2026; GCC High to follow in December (tentative) | Public Sector Blog, 18 Nov 2026 |
| Copilot Workspaces | 1 | Suggested Workspaces, recent activity and Work IQ memory (Frontier now, worldwide December) | What's New in Microsoft Copilot, November 2026 |
| Adjacent: November Copilot roundup | 5 | Teams intelligent call delegation (public preview) and consecutive interpretation; admin-led Copilot onboarding; Microsoft 365 Insights Agent; HR Documents and Policies plugin; Copilot in PowerPoint Brand Kit updates | What's New in Microsoft Copilot, November 2026 |

## Checked and not added

- Foundry browser automation tool and hosted agent shared subnet IPs, private CA trust and Azure Policy egress governance: already in the data.
- Azure DocumentDB on Azure Arc and on Azure Local, VS Code extension and near-instant clusters: already in the data.
- Azure Cosmos DB developer tools post (data modeller, Cosmos DB Shell GA, managed MCP server): already in the data.
- Azure AI Gateway GA post: already covered by the existing Azure AI Gateway row.
- The news.microsoft.com Windows security URL of 19 Nov redirects to the Windows Ignite post already cited.
- November roundup items already covered: Office in Copilot, Cowork Auto and proactive suggestions, Cowork Brand Kit, sales skills, Copilot in OneNote, SharePoint tools in Work IQ. Items released in October or with no Ignite link (SharePoint live custom views, PowerPoint Live interactive slides, SharePoint AI input widget) were not added.

## Status changes

- None found. No official source confirmed a preview-to-GA move after 30 November 2026. The Foundry deployment to customer-owned AKS is still described as public preview targeted for early December.

## Gaps still open

- Security Copilot: still no Ignite-dated official post found.
- Power Automate, Power Pages, Copilot Studio and Exchange Online: no further official Ignite posts found.
- Industry solutions beyond Dragon Copilot: none verified (Cowork in GCC is the only new public sector item).
