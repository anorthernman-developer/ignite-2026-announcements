# Parallel runs, 8 December 2026

Run 9 of the tracker: one Parallel deep research run, one monitor-style sweep and one status sweep, compared with data/announcements.xlsx (231 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (search-terms section 2 prompt in the run 8 form, with status changes since 7 December, a line naming the gap areas, and the 94 source pages already cited in the data excluded) | `parallel-cli research run --processor ultra --text`, blocking with `--timeout 3000`. Run id `trun_249f1a154b184817b7631a13709d2326` | Completed at ultra (high effort) in about 15 minutes (started 09:18 GMT, saved 09:33 GMT) | 6 official Ignite product-team posts not cited before (Azure Resource Manager MCP server, Machine Configuration, Azure Database for PostgreSQL, Azure Mv4, Microsoft and SAP, App Service) plus the Workload Center for SAP post; no officially confirmed status change dated after 7 December | [deep-research-ultra.md](deep-research-ultra.md), [deep-research-ultra.json](deep-research-ultra.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-05`, 5 keyword queries, 20 results | Completed | 20 pages; 1 official Ignite post not cited before (people and org context in Work IQ) | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (December status changes) | `parallel-cli search`, mode advanced, `--after-date 2026-12-04`, 5 keyword queries, 15 results | Completed | 15 pages; 2 dated official status changes (Foundry hosted agents on your own AKS, 7 Dec; Copilot Code for Windows Insiders, 4 Dec) | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Verification fetches | `parallel-cli extract --full-content` of 11 official pages | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (10 rows, total now 241)

Each row was checked on the official page named, read on 8 December 2026. All 10 are Ignite announcements or status changes to Ignite announcements.

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Microsoft Foundry | 1 | Hosted agents on your own AKS cluster, public preview (status change; announced at Ignite for early December) | Microsoft Foundry Blog, 7 Dec 2026 |
| Copilot Code | 1 | Preview for Windows Insiders in the US and Canada with Microsoft 365 Premium or Pro; Frontier rollout for work accounts (status change) | Windows Insider Blog, 4 Dec 2026 |
| Work IQ | 1 | People and org context; Workforce Intelligence plugin for Cowork and Workforce Insights Agent (Frontier) | Microsoft Copilot Blog, 16 Nov 2026 |
| Azure Database for PostgreSQL | 2 | Ultra Disk, SSD v2 autogrow, Chaos Studio zone-down and private endpoint migration (GA); immutable PITR and daily long-term backups (preview); PostgreSQL 19 (preview, East Asia), Citus CDC (preview), diskless SKUs, v7 SKUs (coming soon) | Microsoft Blog for PostgreSQL, 17 Nov 2026 |
| Azure Virtual Machines | 1 | Mv4 Medium Memory (GA), Mbv4 (public preview), Mv4 with CXL (private preview) | SAP on Microsoft blog, 17 Nov 2026 |
| Microsoft and SAP | 1 | Sentinel for SAP SuccessFactors, Defender SAP critical assets, ISOC SAP fee waiver and ingestion price, Azure Backup for HANA scale-out (preview), ABAP in VS Code | SAP on Microsoft blog, 17 Nov 2026 |
| Azure Machine Configuration | 1 | Portal hub, baseline remediation (public preview), CIS Windows Server and STIG Linux baselines | Azure Governance and Management Blog, 16 Nov 2026 |
| Azure Resource Manager | 1 | ARM MCP server write, deployment and cost tools; Skills (experimental) | Azure Governance and Management Blog, 13 Nov 2026 (Ignite post) |
| Azure App Service | 1 | Geo-redundancy, Markdown for Agents and plan start and stop (public preview); .NET 11 and Python 3.15 GA | Apps on Azure Blog, 17 Nov 2026 |

Updated row: Azure Workload Center for Oracle and SAP now shows limited preview, the 11 regions for the SAP preview and the no-fee preview terms (secondary source: Workload Center for SAP announcement, 17 Nov 2026).

## Checked and not added

- HorizonDB native Terraform support (GA claimed on a third-party page dated 7 Dec): no official announcement found.
- Teams October to December roundup (4 Dec), Viva Glint November newsletter, Intune "faster device management" post, financial services industry post and Security Copilot Learn pages: no separately dated Ignite announcement in them.
- Logic Apps Aviators December newsletter (7 Dec): Logic Apps Standard SDK refresh items are not tied to Ignite.
- Third-party pages (Foundry Local GA on Azure Local, security agents news, Dynamics December updates): not used as sources; Foundry Local on Azure Local is already a GA row.
- Existing row "Foundry hosted agents scale and enterprise controls" still says bring-your-own AKS was targeted for early December; the new status-change row records the 7 December public preview.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, Teams and industry solutions beyond Dragon Copilot, manufacturing and SAP: still no official Ignite post found.
