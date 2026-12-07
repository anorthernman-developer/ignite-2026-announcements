# Parallel runs, 7 December 2026

Run 8 of the tracker: one Parallel deep research run, one monitor-style sweep and one status sweep, compared with data/announcements.xlsx (217 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (prompt from search-terms section 2 in the run 7 form, with status changes since 2 December, December GA of Ignite previews, Microsoft Learn "What's new" pages, Microsoft 365 roadmap and Message center posts added, and the 87 source pages already cited in the data excluded) | `parallel-cli research run --processor ultra --text --no-wait`, then one poll with `--timeout 1500`. Run id `trun_249f1a154b1848178d8d4c5817a64a29` | Completed at ultra (high effort) in about 15 minutes (queued 09:20 GMT, saved 09:35 GMT). No fallback needed | 3 official posts not cited before with Ignite links (Fabric November 2026 feature summary, Microsoft Marketplace Ignite post, Azure "on your terms" recap of 2 Dec), several official follow-ups whose Ignite attribution it left open, and no confirmed preview-to-GA change dated 3 to 7 December | [deep-research-ultra.md](deep-research-ultra.md), [deep-research-ultra.json](deep-research-ultra.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-02`, 5 keyword queries, 20 results | Completed | 20 pages; 2 official sources not cited before (Azure SRE Agent Ignite post, December Entra roundup) | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (December status changes) | `parallel-cli search`, mode advanced, `--after-date 2026-12-01`, 5 keyword queries, 15 results | Completed | 15 pages; 4 more official sources dated 1 to 4 December (security roundup, Azure "on your terms" recap, Azure Arc portal updates, Windows 365 November recap) and the Foundry bring-your-own AKS Learn page | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Verification fetches | `parallel-cli extract --full-content` of 10 official pages | Completed | Release status checked on each page | verification-fetch-*.json |

## What was added (14 rows, total now 231)

Each row was checked on the official page named, read on 7 December 2026. Ten rows are Ignite announcements; four are marked adjacent (three from the Fabric November feature summary, one from the December security roundup).

| Product | Rows | Headline items | Source |
| --- | --- | --- | --- |
| Azure SRE Agent | 1 | Grafana, Azure CLI and connector triggers (public preview); Slack (private preview) | What's new in Azure SRE Agent at Ignite 2026, 17 Nov 2026 (updated 1 Dec) |
| Azure Arc | 1 | Configuration Manager connector, Machine Inventory, VM Applications (public preview), Azure File Sync setup and Security Baselines (preview), ESU enrolment in AWS and Google Cloud, Upgrade Insights, Quick Machine Recovery; Enable Services Wizard and Network Security Perimeter coming soon | Azure Arc portal updates at Ignite 2026, 1 Dec 2026 |
| Azure IoT | 1 | IoT Hub to Fabric Eventstreams, IoT Operations 2610 to OneLake, IoT Operations Essentials, MCP server and gateway and inference connector (preview), Azure Device Registry, Arm64 | Azure blog, 2 Dec 2026 |
| Azure Local | 1 | Multitenancy coming soon (preview sign-ups open), multi-GPU inference on validated systems, confidential GPUs coming soon to public preview | Azure blog, 2 Dec 2026 |
| Microsoft Entra | 4 | MCP firewall and agentic traffic controls (public preview); Agent ID lifecycle policies and Conditional Access for Windows 365 for Agents (GA); PIM expansion (public preview, custom extensions GA); Conditional Access policy plans (public preview) | Entra Ignite post, 17 Nov 2026, with the December Entra roundup, 3 Dec 2026 |
| Microsoft Perception | 1 | Identity Risk Reduction Agent with two playbooks and the Reduce exposure risk playbook (public preview) | December Entra roundup and December security roundup, 3 Dec 2026 |
| Microsoft Intune (adjacent) | 1 | CIS audit for Windows devices (preview, including GCC High and DoD; needs Advanced Analytics) | December security roundup, 3 Dec 2026 |
| Microsoft Fabric (adjacent) | 3 | Dataflow Gen2 updates (GA and preview); data agents (Advanced NL2SQL and DAX GA, Copilot Chat GA, new previews); Data Engineering previews | Fabric November 2026 feature summary, 17 Nov 2026 |
| Microsoft Marketplace | 1 | Private offer requests, one-step purchase, future-dated agreements and Saudi Arabia and Malaysia (available); 16-currency pricing (coming soon); multi-vendor offers with services (early 2027) | Microsoft Marketplace Ignite post, 19 Nov 2026 |

## Checked and not added

- No status change to an existing row was confirmed. The Learn page for Foundry hosted agents on your own AKS cluster (updated 3 Dec 2026) says the feature is in preview, which matches the early December target in the existing row; the row was left as it is until a dated announcement appears.
- Windows 365 November recap (4 Dec 2026): items already covered by the Windows 365 Ignite rows.
- Azure AI Gateway GA post, Azure Monitor agent observability deep dive and the SRE Agent Container Apps post: content already in existing rows.
- Teams October to December roundup, Power Pages inventory preview, Copilot Studio Learn page, Azure Virtual Desktop Learn page and the Copilot for Government post (compliant web search targeted for Q2 2027): the deep research could not tie these to Ignite or separate them from covered items, so they were left out.
- Other December Entra roundup items (hard deletion protection, guest sponsors in My Account, External ID developer features and others) are monthly releases without a stated Ignite link and were not added.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and industry solutions beyond Dragon Copilot and manufacturing: still no official Ignite post found.
