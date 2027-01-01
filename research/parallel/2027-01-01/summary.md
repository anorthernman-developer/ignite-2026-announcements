# Run 22 summary: 1 January 2027

- Time: 1 January 2027, 09:26 GMT
- Added: 4 announcements. Total: 314.

## Added announcements

- Microsoft Perception (IGN26-SEC-043): Posture Prioritization Agent and Plan for posture remediation playbook generally available. Status: GA. Source: [Microsoft Security Exposure Management Blog](https://techcommunity.microsoft.com/blog/securityexposuremanagement/introducing-new-exposure-management-capabilities-in-microsoft-perception/4569977).
- Microsoft Baseline Security Mode (IGN26-SEC-042): On-Premises Baseline Security Mode for Exchange Server, SharePoint Server and Skype for Business Server. Status: Announced; release date not stated. Source: [Microsoft 365 Blog](https://techcommunity.microsoft.com/blog/microsoft_365blog/ignite%E2%80%9926-spotlight-announcing-microsoft-baseline-security-mode-2026-general-ava/4572694).
- Azure Monitor (IGN26-AZ-088): Azure Monitor Tracing Platform and Trace Analytics in public preview. Status: Public preview. Source: [Azure Observability Blog](https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966).
- Azure HorizonDB (IGN26-DATA-035): Private Link, Microsoft Entra authentication and user-assigned managed identities GA, with customer-managed keys in public preview. Status: Mixed: GA and public preview. Source: [Azure SQL Blog](https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-azure-database-security-stronger-encryption-simpler-identity-and-ne/4575935).

## Research and searches

- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b1848178acb9a01eb13e4dc`) and completed in about 1 minute. The prompt excluded 148 cited source pages (14,026 characters) and added a request to list capabilities quoted from already excluded roundups.
- One monitor-style sweep ran through `parallel-cli search` (`search_8824ab89de7b0fa885ef688da067a43a`), using the monitor query from `search-terms/parallel-search-terms.md` in advanced mode with 3 keyword queries and an after-date of 17 November 2026. It returned 20 results: 18 matched cited source URLs, 1 was an uncited Microsoft Perception post and 1 was a Live News entry URL for an announcement already tracked.
- The Microsoft Perception additions came from the monitor sweep. The Azure Monitor and Azure HorizonDB additions came from two uncited posts in the deep research report, checked capability by capability against existing rows.
- All 4 source pages returned HTTP 200 and were read in full on 1 January 2027. The Microsoft Security Blog post on Microsoft Perception (already cited) also states that the Posture Prioritization Agent is generally available.
- No status change to an Ignite 2026 announcement since 31 December 2026 was confirmed. Foundry hosted agents on customers' own AKS remain in public preview (since 4 December 2026), and Copilot Code is still described on Microsoft Learn as rolling out gradually.

## Not added

- Azure SQL Database and Azure Database for PostgreSQL items in the [Azure database security post](https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-azure-database-security-stronger-encryption-simpler-identity-and-ne/4575935) (AES-256 keys for TDE, TDE scan suspend and resume, regex dynamic data masking, database-level managed identity, private endpoint migration): already covered by IGN26 rows citing the Azure SQL and PostgreSQL Ignite posts.
- Other capabilities in the [Azure Monitor agent observability post](https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966) (cross-agent debugging, external-agent observability, image, PDF and audio inspection, Health Models, protected tables, PII redaction, Fabric app observability): already covered by existing Azure Monitor and Fabric rows.
- Risk Reduction Agent, vulnerability remediation through Intune, vulnerability shielding, AI Readiness Initiatives and the on-premises security initiative from the Microsoft Perception exposure post: already covered. The post says AI Readiness Initiatives come to preview in January 2027; this is not yet a confirmed status change.
- Teams developer recap (16 December 2026), Teams October to December roundup, Copilot for Government update (21 December 2026), healthcare and manufacturing recaps: no distinct Ignite 2026 capability beyond excluded pages, or no statement tying the items to Ignite.
- Azure Virtual Desktop regional host pools: operational follow-up detail, not a new Ignite announcement.
- Copilot Code GA rollout (MC1587361): detail comes from a third-party archive; the roadmap rollout is already tracked as IGN26-COP-044.
- Windows 365 partner features from the November recap: previously reviewed; the page does not tie them to Ignite 2026.
