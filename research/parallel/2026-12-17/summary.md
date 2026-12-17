# Parallel runs, 17 December 2026

Run 13 of the tracker: one Parallel deep research run, one monitor-style sweep, one status sweep and one follow-up sweep, compared with data/announcements.xlsx (270 rows before this run).

| Run | Effort or mode | Status | Items returned | Files |
| --- | --- | --- | --- | --- |
| Deep research (the run 12 prompt with status changes since 16 December, a Copilot Code GA check on blogs and Learn, the gap areas, azurecompute added to the product-group boards, and all 122 source pages already cited in scripts/data.py excluded) | `parallel-cli research run -f prompt.txt --processor pro --text --no-wait --json`, then `research poll`. Run id `trun_249f1a154b1848178ad4371340b20c58` | Completed at pro (high effort) in about 2 minutes 15 seconds (started 09:16 GMT). Prompt 12,824 characters, no truncation | The Windows security Ignite post (17 Nov), not cited before, which led to the post-quantum TLS and passwordless posts and gave 3 rows; no confirmed status change after 16 December; Copilot Code GA not confirmed on a blog or Learn page | [deep-research-pro.md](deep-research-pro.md), [deep-research-pro.json](deep-research-pro.json), [prompt.txt](prompt.txt) |
| Monitor sweep (query from search-terms section 1) | `parallel-cli search`, mode advanced, `--after-date 2026-12-16`, 5 keyword queries, 20 results | Completed | 20 pages; the Intune December update (15 Dec) gave 1 row | [monitor-sweep.md](monitor-sweep.md), [monitor-sweep.json](monitor-sweep.json) |
| Status sweep (status changes on or after 16 December) | `parallel-cli search`, mode advanced, `--after-date 2026-12-16`, 4 keyword queries, 20 results | Completed | 20 pages; GitHub changelog items of 16 Dec (Copilot in Xcode GA, MCP Apps preview) have no Ignite link; nothing added | [monitor-sweep.md](monitor-sweep.md), [status-sweep.json](status-sweep.json) |
| Follow-up sweep (official follow-ups 11 to 17 December) | `parallel-cli search`, mode advanced, `--after-date 2026-12-11`, Microsoft and GitHub domains only, 5 keyword queries, 20 results | Completed | 20 pages; the Perception MCP server GA post (15 Dec) and the Agent 365 connected platforms post (16 Dec) gave 2 rows | [monitor-sweep.md](monitor-sweep.md), [followup-sweep.json](followup-sweep.json) |
| Copilot Code GA check | Microsoft 365 roadmap items 571887 and 579904 through the Microsoft Release Communications connector | Completed | 571887 unchanged since 16 Dec (Rolling out, GA ring December 2026); 579904 (Learning Agent personalisation) has no Ignite link | [copilot-code-roadmap-check.json](copilot-code-roadmap-check.json) |
| Verification fetches | `parallel-cli extract` of 10 pages | Completed | Release status and Ignite link checked on each page | verification-fetch-*.json |

## What was added (6 rows, total now 276, all from Ignite)

| Product | Headline items | Status | Source |
| --- | --- | --- | --- |
| Microsoft Perception | Perception MCP server for GitHub Copilot CLI, VS Code, Foundry, Logic Apps, ChatGPT and Claude (status change) | GA | Microsoft Perception blog, 15 Dec 2026 |
| Microsoft Agent 365 | Entra Agent ID for agents synced from 11 connected platforms; guided setup with capability panel | Rolling out, completing December 2026; setup in preview | Agent 365 blog, 16 Dec 2026 |
| Microsoft Intune | Software compliance policy for Windows (restricted apps, including local AI agent hosts); Enterprise App Management automatic updates (status change) | Public preview; GA | Microsoft Intune blog, 15 Dec 2026 |
| Windows 11 | Pure post-quantum key exchange (ML-KEM) and authentication (ML-DSA) in the Windows TLS stack | Available (October 2026 security update) | Windows Experience Blog, 17 Nov 2026; Microsoft Security Community Blog |
| Windows 11 | Windows Hello improvements and event logs, web sign-in for hybrid joined devices, NFC tap indicator, security key passkey management, Security page in Settings | Preview (Windows Insider Experimental channel) | Windows IT Pro Blog, 17 Nov 2026 |
| Windows 11 | IAKerb, remote lock, BitLocker TPM and PIN for standard users, Pluton Key Storage Provider | Preview (Windows Insider Experimental channel) | Windows IT Pro Blog, 17 Nov 2026 |

## Checked and not added

- GitHub Copilot in Xcode GA (16 Dec), MCP Apps in the GitHub Copilot app (public preview, 16 Dec) and on-demand secret scanning in VS Code Chat (15 Dec): no stated Ignite link.
- Ignite 2026 recap: building AI agents that work with your team (Microsoft 365 Developer Blog, 16 Dec): HTML widgets and socket mode are already in the Teams agent experiences row.
- Owning the learning loop (Command Line, 11 Dec): Foundry continuous improvement and Microsoft-Decision-1.1, already covered.
- Windows 365 November recap (from the deep research): admin alerting GA in GCC and GCC High has no stated Ignite link.
- Mistral Large in Cowork (MC1595000) and Learning Agent personalisation (roadmap 579904): no stated Ignite link; the Message center item was seen only on a third-party mirror.
- Windows endpoint security platform GA and Windows baseline protection preview, named in the Windows security post: already in existing Windows 11 rows.

## Known gaps

- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.
- Copilot Code: the roadmap shows Rolling out, but no blog or Learn page announcing GA had been found on 17 December.
