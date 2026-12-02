# Parallel runs, 2 December 2026

Run 7 of the tracker: one Parallel deep research run and one monitor-style sweep, compared with data/announcements.xlsx (202 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (prompt from search-terms section 2 in the run 6 form, with status changes since 1 December, monthly product roundups and GCC or GCC High rollouts added, and the 77 source pages already cited in the data excluded) | `parallel-cli research run --processor ultra --text --no-wait`, then bounded polls. Run id `trun_249f1a154b184817a15d729cb4c73274` | Completed at ultra (high effort) in about 20 minutes (started 09:20 GMT, saved 09:40 GMT). The first 600-second poll timed out locally; a second poll collected the result. No fallback needed | 5 official posts not cited before (Copilot Studio, GitHub Copilot in JetBrains, Logic Apps Automation, Defender threat intelligence, AI Business Solutions partner recap), 7 secondary-only date leads (not added) and no confirmed status changes after 1 December | [deep-research-ultra.md](deep-research-ultra.md), [deep-research-ultra.json](deep-research-ultra.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-11-30`, 5 keyword queries, 20 results | Completed | 20 pages; 2 new official sources (Azure Compute Ignite post, JetBrains changelog) | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Verification fetches | `parallel-cli extract` of 13 official pages (full content for 7) | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (15 rows, total now 217)

Each row was checked on the official page named, read on 2 December 2026. Fourteen rows are Ignite announcements; one partner offer row is marked adjacent.

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Azure Virtual Machines | 6 | VM adaptive placement (public preview); compute templates (limited preview); DHasv8, DHalsv8 and EHasv8 AMD Venice VMs (preview) and Ebsv6 VMs (GA); Spot Plus and DT VMs (announced, DT by sign-up); Metadata Security Protocol (GA) and Periodic Assessment for scale sets (public preview); Compute Gallery Soft Delete (GA) and Windows Remote Recovery (public preview) | Azure Compute Ignite post, 20 Nov 2026, and the linked product posts |
| Azure Compute Fleet | 1 | IBM Spectrum integrations, Azure Bulk Actions and Direct Virtualization for OpenShift on Azure (release stage not stated) | Azure Compute Ignite post |
| Azure Container Instances | 1 | Serverless sandboxes (public preview) and Quick Attach/Detach storage (limited preview) | Azure Compute Ignite post |
| Azure confidential computing | 1 | AMD Turin v7 confidential VMs (gated preview); confidential VM migration and large OS-disk encryption (GA); TDX Connect showcase; Project Nova demonstration | What's new in Azure confidential computing, Ignite 2026, 17 Nov 2026 |
| Azure resiliency | 1 | Azure Infrastructure Resiliency Manager GA, with resiliency agent, Azure Backup Region of Choice and cyber recovery | Azure Compute Ignite post |
| Azure Logic Apps | 1 | Logic Apps Automation preview refresh: new built-in connectors, templates, designer, Decision actions (public preview), VNet integration, new hosting, rollout to most public regions | What's new in Logic Apps Automation at Ignite 2026, 17 Nov 2026 |
| GitHub Copilot | 1 | JetBrains Ignite releases: cloud sandbox, remote access, browser use and on-device voice dictation (public preview); JetBrains 2025.2 support ended | GitHub changelog, 17 Nov 2026 |
| Microsoft Copilot Studio | 1 | Customer conversation harness and agent sharing GA; CLI, Copilot Studio MCP and creation from Cowork and Code in public preview | Copilot Studio blog, 18 Nov 2026 |
| Microsoft Defender | 1 | Zero-day and emerging threats experience in threat intelligence (public preview) | Microsoft Security Community Blog, 17 Nov 2026 |
| Adjacent: partner offers | 1 | Microsoft 365 E7 AI Activation Offer (USD 7,500 in Copilot Credits for 300+ E7 licences on a new CSP subscription) and Copilot in 30 trial extended to 31 Mar 2027, with a new trial SKU from 1 Dec 2026 | AI Business Solutions partner Ignite recap, 19 Nov 2026 |

## Checked and not added

- Foundry human-in-the-loop evaluation (golden datasets and task-level rubrics, public preview): already covered by the Foundry Insights row (human annotation and task-level rubric evaluators in preview).
- Business Central and Copilot Business bundles from 1 January 2027: already in the data from the November Partner Center announcements.
- Copilot Studio Agent Accounts entering public preview in December 2026 and app creation GA: already in the data.
- Maia 300, Cobalt 200 (Mpsv4 and Lpsv5), VR72 confidential computing, Azure Confidential Clean Rooms, AKS Intel TDX confidential node pools and Agent Grid: already in the data. The ACI serverless sandboxes row may relate to the Book of News "Agent Sandbox" item; it is kept separate because it names the service and gives a release stage.
- Lasv5 and Laosv5 VMs: the Azure Compute post mentions them but does not present them as new at Ignite, so not added.
- The .NET decision agent article (1 Dec 2026) and the Microsoft 365 community recap (25 Nov 2026): no new product or status change.

## Secondary-only leads (not added)

The deep research listed dates from third-party recaps that no official page confirmed: Agent 365 Business Analytics and Teams meeting-artifact label inheritance in GCC High (December), Planner tab in shared and private channels (January 2027), Power Pages MCP server GA moving to January 2027, and Copilot Studio Python code node (1 Dec), document generation (3 Dec) and Dataverse agent users (8 Dec). Check these again on the next run.

## Status changes

None confirmed. No official source showed a preview-to-GA move on 1 or 2 December 2026 for any existing row.

## Known gaps

- Security Copilot, Power Automate, Power Pages, Exchange Online, Teams end-user features and industry solutions beyond Dragon Copilot: still no official Ignite post found.
