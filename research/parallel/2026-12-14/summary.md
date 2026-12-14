# Parallel runs, 14 December 2026

Run 10 of the tracker: one Parallel deep research run, one monitor-style sweep and one status sweep, compared with data/announcements.xlsx (241 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (the run 9 prompt with status changes since 8 December, December GA examples such as Copilot Code, the gap areas and the 104 source pages already cited in scripts/data.py excluded) | `parallel-cli research run -f prompt.txt --processor ultra --text --no-wait --json`, then `parallel-cli research poll --timeout 3000`. Run id `trun_249f1a154b1848179c203318c6e2405e` | Completed at ultra (high effort) in about 13 minutes (started 09:19 GMT). The prompt was 15,103 characters and the CLI cut it to 15,000, so the last one or two excluded URLs in the list were dropped | Official follow-ups not cited before: Copilot security and governance (8 Dec), Copilot Studio (9 Dec), Copilot for government (19 Nov), GitHub Copilot Fusion (17 Nov), Power BI at Ignite (17 Nov), Dynamics 365 ERP (19 Nov). It treated Copilot Code GA (MC1587361) as an unverified lead and found no officially confirmed preview-to-GA change dated after 8 December | [deep-research-ultra.md](deep-research-ultra.md), [deep-research-ultra.json](deep-research-ultra.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-08`, 5 keyword queries, 20 results | Completed | 20 pages; 4 official posts not cited before (Copilot governance 8 Dec, Copilot Studio 9 Dec, Copilot connectors 10 Dec, Elastic SAN Next Generation 17 Nov) | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (December status changes) | `parallel-cli search`, mode advanced, `--after-date 2026-12-08`, 5 keyword queries, 20 results | Completed | 20 pages; Sentinel connector builder agent GA (8 Dec) and the Copilot Code GA Message center lead (10 Dec, third-party mirror) | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Copilot Code GA check | `parallel-cli search` after 8 Dec, plus the Microsoft 365 roadmap item 571887 through the Microsoft Release Communications connector | Completed | Only the mc.merill.net mirror of MC1587361 and third-party write-ups; roadmap 571887 still shows GA December 2026, status In development; Learn page still says Frontier | [copilot-code-ga-check.json](copilot-code-ga-check.json) |
| Verification fetches | `parallel-cli extract --full-content` of 12 pages | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (10 rows, total now 251)

Each row was checked on the official page named, read on 14 December 2026. Nine are Ignite announcements or status changes to them; one is adjacent.

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Microsoft 365 Copilot | 1 | Compliant web search (Web IQ inside the compliant boundary): GA Q1 2027 commercial, Q2 2027 GCC and GCC High | Microsoft Copilot Blog, 8 Dec 2026 (Ignite 2026 updates); Public Sector Blog, 19 Nov 2026 |
| Microsoft Agent 365 | 1 | Tool governance for Copilot and Cowork, GA (status change) | Microsoft Copilot Blog, 8 Dec 2026 |
| Microsoft Purview | 1 | Retention and deletion for Copilot memory (GA); built-in SIT accuracy (January 2027); DLP policy tips with URLs (public preview January 2027); excluding external-sender email from grounding (public preview) | Microsoft Copilot Blog, 8 Dec 2026 |
| Microsoft 365 Copilot (government) | 1 | Edit with Copilot shipped to GCC, GCC High and DoD; updated models and Auto; Cowork GCC High coming soon | Public Sector Blog, 19 Nov 2026 (Ignite session post) |
| Microsoft Copilot Studio | 1 | Memory GA; agent accounts in Frontier preview; MCP apps, msagent CLI and Power Platform Admin plugin in Cowork in preview; computer use; spending management (status change) | Microsoft Copilot Blog, 9 Dec 2026 |
| Microsoft Sentinel | 1 | Connector builder agent in VS Code GA (status change; Ignite said GA by end of November) | Microsoft Security Community Blog, 8 Dec 2026 |
| Azure Elastic SAN | 1 | Elastic SAN Next Generation public preview (Business Critical tier, Direct Attach; France Central and Southeast Asia) | Azure Storage Blog, 17 Nov 2026 |
| Power BI | 1 | Semantic views on Apache Ossie (public preview); Power BI Desktop for Apps (public preview; Pro in coming weeks, PPU later) | Power BI Updates Blog, 17 Nov 2026 |
| GitHub Copilot | 1 | Copilot Fusion on github.com, Visual Studio and GitHub Mobile beta, with new models | GitHub changelog, 17 Nov 2026 |
| Copilot connectors (adjacent) | 1 | Connector write actions GA, connectors in Work IQ, ServiceNow connector, 22 new connectors | Microsoft Copilot Blog, Copilot Connectors Update November 2026, 10 Dec 2026 |

Schema: added "Adjacent (November 2026 Copilot Connectors update)" to the ignite_scope values in metadata/schema.json and the taxonomy.

## Checked and not added

- Copilot Code GA: Message center MC1587361 (10 Dec) says a phased Standard Release rollout from mid-December 2026 and Deferred Release from mid-January 2027. The only public copy is the third-party mc.merill.net archive; the official Message center needs tenant sign-in, roadmap 571887 still says In development with GA December 2026, and the Learn overview still says Frontier. Not added until a public official page confirms it or it is checked in a tenant's Message center.
- Dynamics 365 ERP with Work IQ deep dive (19 Nov): overlaps the existing Dynamics 365 ERP in Work IQ public preview row.
- Web IQ Commerce APIs (9 Dec), GitHub changelog items from 9 to 12 Dec (image generation GA, programmatic tool calling, decision models, GitHub Desktop 4.0, GPT-6.3 Astra, Office files in the Copilot app): no stated Ignite link.
- Azure Monitor ingestion ID for OpenTelemetry GA (6 Dec), Fabric data agent topics GA (Learn, December), Visual Studio 18.13 (8 Dec), Azure Virtual Desktop what's new: no stated Ignite link or not after 8 December.
- Foundry hosted agents Learn page (updated 10 Dec): no GA for bring-your-own AKS.
- Financial services article (18 Nov): customer evidence, not a product release.
- Third-party recaps: not used as sources.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, Teams and most industry solutions: still no official Ignite post found.
