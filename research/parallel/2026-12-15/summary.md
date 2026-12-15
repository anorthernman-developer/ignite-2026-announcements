# Parallel runs, 15 December 2026

Run 11 of the tracker: one Parallel deep research run, one monitor-style sweep and one status sweep, compared with data/announcements.xlsx (251 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (the run 10 prompt with status changes since 14 December, a Copilot Code GA check, the gap areas and all 114 source pages already cited in scripts/data.py excluded) | `parallel-cli research run -f prompt.txt --processor pro --text -o deep-research-pro`. Run id `trun_249f1a154b18481789ffcbe0af1cd4eb` | Completed at pro (high effort) in 3 minutes (started 09:18 GMT). The URL list was shortened (https://, www. and /en-us/ dropped, techcommunity slugs cut to the board and numeric post id), so the prompt was 11,943 characters and nothing was truncated | 4 official posts not cited before (Intune local AI agent guide, enhanced Copilot in Viva Engage, Windows 365 November recap, Teams October to December roundup) and a .NET decision-agent tutorial; all overlap existing rows. No public official confirmation of Copilot Code GA and no confirmed status change after 14 December | [deep-research-pro.md](deep-research-pro.md), [deep-research-pro.json](deep-research-pro.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-14`, 20 results | Completed | 20 pages; 2 official pages not cited before (Copilot Cowork Learn "What's new", healthcare post-Ignite recap), neither giving an Ignite-linked new item | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (status changes after 14 December) | `parallel-cli search`, mode advanced, `--after-date 2026-12-14`, 3 keyword queries, 20 results | Completed | 20 pages, mostly third-party; one write-up led to the official Azure Storage Ignite 2026 roundup (Azure Blog, 9 Dec), which gave all 9 new rows; another led to the Foundry plugin GA post (14 Dec) | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Copilot Code GA check | Microsoft 365 roadmap item 571887 through the Microsoft Release Communications connector | Completed | Unchanged: GA December 2026, status In development, last modified 17 Nov 2026 | [copilot-code-roadmap-check.json](copilot-code-roadmap-check.json) |
| Verification fetches | `parallel-cli extract` of 11 pages (plus a direct read of the Azure Storage post for the full text) | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (9 rows, total now 260)

All nine come from "Azure Storage innovations built to evolve for AI, cloud-native and mission-critical applications" (Azure Blog, 9 December 2026), which presents them as the Azure Storage announcements from Ignite 2026. Each row was checked on that page on 15 December 2026.

| Product | Headline items | Status |
| --- | --- | --- |
| Azure Blob Storage | Turbo tier, Blob over RDMA with GPU Direct Storage, session-based authentication (preview); accelerated listing; user-bound user delegation SAS (GA) | Mixed |
| Azure Storage | Distributed Accelerator for Cloud Storage (open source), BlobFuse caching and AzureBlobBackend for LangChain Deep Agents (preview), Blob mounts in Container Apps sandboxes (GA) | Mixed |
| Azure Storage Discovery and Storage Actions | Advanced capacity insights (preview), egress details (GA), Mock Run (GA) | Mixed |
| Azure Managed Lustre | 120 PiB per namespace and 2.5 TB/s, online expansion GA, rebalancing and AKS support in preview | Mixed |
| Azure Data Lake Storage | Vectored read in the ABFS driver | Status not stated |
| Azure Disk Storage | Storage fault domains, multi-disk crash-consistent and immutable snapshots (preview); instant access through VM restore points (GA) | Mixed |
| Azure Files | Scale Performance on SSD, NFS on Standard HDD, revert snapshot, Storage Mover cross-region replication, NFS vaulted backup (preview); SMB metadata caching (GA) | Mixed |
| Azure NetApp Files | Large-volume breakthrough mode (GA), extra-large volumes to 7.2 PiB (preview) | Mixed |
| Azure Catalyst | NAS assessment (public preview) | Public preview |

## Checked and not added

- Copilot Code GA: still only the third-party mirror of Message center MC1587361 (10 Dec) and third-party write-ups. Roadmap 571887 is unchanged (In development, GA December 2026); the Learn FAQ still says Frontier, and "Use Copilot Code" (updated 15 Dec) does not state GA.
- Plugin for Microsoft Foundry in the GitHub Copilot app, GA (Microsoft Developer Community Blog, 14 Dec): the public preview predates Ignite and the post gives no Ignite link.
- Copilot Cowork Learn "What's new", December 2026 (local browser actions, projects in Cowork and Chat, Mistral Large 4, Accounting plugin GA): no stated Ignite link.
- Intune local AI agent governance guide (17 Nov): software compliance and agent containment previews are already covered by the Intune row (local agent controls in preview).
- Enhanced Copilot in Viva Engage (18 Nov): already covered by the Viva Engage plugin row; the post adds a rollout to mid-December and the Microsoft 365 Copilot licence requirement.
- Teams October to December roundup (4 Dec): Agentic Users is described without an Ignite link or an explicit GA date, so the existing public preview row stands.
- Windows 365 Direct Stream (November recap, 4 Dec) and Microsoft-Decision-1.1 image input (.NET tutorial, 1 Dec): already covered.
- Healthcare post-Ignite recap (14 Dec) and third-party recaps: no new announcements, not used as sources.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.
