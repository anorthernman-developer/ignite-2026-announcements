# Parallel runs, 16 December 2026

Run 12 of the tracker: one Parallel deep research run, one monitor-style sweep, one status sweep and one follow-up sweep, compared with data/announcements.xlsx (260 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (the run 11 prompt with status changes since 15 December, a Copilot Code GA check, the gap areas, a new line asking for Azure Blog product-area roundups and product-group boards, and all 115 source pages already cited in scripts/data.py excluded) | `parallel-cli research run -f prompt.txt --processor pro --text -o deep-research-pro`. Run id `trun_249f1a154b184817baeda160e6c0e0c8` | Completed at pro (high effort) in about 2 minutes 15 seconds (started 09:19 GMT). Prompt 12,264 characters, no truncation | 1 official Ignite post not cited before (Azure Databricks integrations, 17 Nov), which gave 2 rows; no confirmed status change after 15 December; Copilot Code GA not confirmed on a blog or Learn page | [deep-research-pro.md](deep-research-pro.md), [deep-research-pro.json](deep-research-pro.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-15`, 5 keyword queries, 20 results | Completed | 20 pages; the Azure Boost Ignite 2026 post (Azure Compute Blog, 15 Dec) gave 3 rows | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (status changes after 15 December) | `parallel-cli search`, mode advanced, `--after-date 2026-12-15`, 4 keyword queries, 20 results | Completed | 20 pages; the GitHub changelog of 15 Dec gave the code review GA status change | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Follow-up sweep (official follow-ups 10 to 16 December) | `parallel-cli search`, mode advanced, `--after-date 2026-12-10`, Microsoft and GitHub domains only, 5 keyword queries, 20 results | Completed | 20 pages; the Document Intelligence and Content Understanding post (11 Dec) gave 2 rows, and the partner modernisation blog (10 Dec) led to the Azure Linux 4 GA post (17 Nov) | [monitor-sweep.md](monitor-sweep.md), [followup-sweep.json](followup-sweep.json) |
| Copilot Code GA check | Microsoft 365 roadmap item 571887 through the Microsoft Release Communications connector | Completed | Changed: status now Rolling out (was In development), GA ring December 2026, modified 16 Dec 2026 00:12 GMT | [copilot-code-roadmap-check.json](copilot-code-roadmap-check.json) |
| Verification fetches | `parallel-cli extract` of 10 pages | Completed | Release status checked on each page | verification-fetch-*.json, [azure-linux-4-check.json](azure-linux-4-check.json) |

## What was added (10 rows, total now 270, all from Ignite)

| Product | Headline items | Status | Source |
| --- | --- | --- | --- |
| Azure Boost | Boost on every new VM series, 400 Gbps through MANA on Esv7 and Edsv7, Dnsv6 network-optimized VMs at 400,000 connections per second | Mixed: GA; preview | Azure Compute Blog, 15 Dec 2026 |
| Azure Boost | Guest RDMA on general-purpose VMs, all regions | Public preview | Azure Compute Blog, 15 Dec 2026 |
| Azure Boost | Compute Disk Cache with Automatic Cache Bypass; protected I/O showcase | Private preview Q1 2027; showcase | Azure Compute Blog, 15 Dec 2026 |
| Azure Document Intelligence and Content Understanding | One product in Foundry and a new Studio; Content Understanding CLI | Mixed: available; preview; GA Q1 2027 | Microsoft Foundry Blog, 11 Dec 2026 |
| Azure Document Intelligence and Content Understanding | Data zone and global processing and newer GPT models GA; Advanced Contextualization updates | Mixed: GA; preview | Microsoft Foundry Blog, 11 Dec 2026 |
| GitHub Copilot | Code review Adaptive and Max effort, Secret Protection AI Scan, dependency and licence scans (status change) | GA | GitHub changelog, 15 Dec 2026 |
| Azure Linux | Azure Linux 4 for VMs and container images | GA | Linux and Open Source Blog, 17 Nov 2026; partner blog, 10 Dec 2026 |
| Azure Databricks | Genie One plugin for Copilot and Cowork; Genie app in Teams | Status not stated | Azure Databricks blog, 17 Nov 2026 |
| Azure Databricks | Genie Ontology with Microsoft IQ; Genie agents in the Microsoft 365 agent registry | Status not stated | Azure Databricks blog, 17 Nov 2026 |
| Copilot Code | Roadmap 571887 moved to Rolling out, GA ring December 2026 (status change) | GA rolling out | Microsoft 365 roadmap, 16 Dec 2026 |

## Checked and not added

- Defender attack surface graph for AI agents (Microsoft Security Community Blog, 15 Dec, public preview for Agent 365 customers): no stated Ignite link; related to the existing Dynamic Agent Risk row.
- Microsoft Entra PIM post (15 Dec): its items are already in the Entra PIM row from the Ignite Entra post.
- How Microsoft Foundry observes, evaluates and improves your agents (15 Dec): a walkthrough of Monitor, Insights and agent optimizer (preview), already covered.
- The path from AI spend to AI value (Azure Blog, 14 Dec): recap of FinOps items already covered.
- Power BI December 2026 feature summary (15 Dec), GitHub Copilot computer use in cloud sessions (15 Dec) and GitHub Enterprise Cloud data residency in India and Brazil (15 Dec): no Ignite link.
- Azure App Service Ignite standup recap (10 Dec, from the deep research): items already in the App Service row.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.
- Copilot Code: the roadmap shows Rolling out, but no blog or Learn page announcing GA had been found on 16 December.
