# Change log

All dates and times are UK time (GMT).

## 1 January 2027, 09:26 GMT: run 22, Parallel deep research and monitor sweep

Added (4 announcements, total now 314, all from Ignite)
- Microsoft Perception (IGN26-SEC-043): Posture Prioritization Agent and Plan for posture remediation playbook generally available. Status: GA. Source: [Microsoft Security Exposure Management Blog](https://techcommunity.microsoft.com/blog/securityexposuremanagement/introducing-new-exposure-management-capabilities-in-microsoft-perception/4569977).
- Microsoft Baseline Security Mode (IGN26-SEC-042): On-Premises Baseline Security Mode for Exchange Server, SharePoint Server and Skype for Business Server. Status: Announced; release date not stated. Source: [Microsoft 365 Blog](https://techcommunity.microsoft.com/blog/microsoft_365blog/ignite%E2%80%9926-spotlight-announcing-microsoft-baseline-security-mode-2026-general-ava/4572694).
- Azure Monitor (IGN26-AZ-088): Azure Monitor Tracing Platform and Trace Analytics in public preview. Status: Public preview. Source: [Azure Observability Blog](https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966).
- Azure HorizonDB (IGN26-DATA-035): Private Link, Microsoft Entra authentication and user-assigned managed identities GA, with customer-managed keys in public preview. Status: Mixed: GA and public preview. Source: [Azure SQL Blog](https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-azure-database-security-stronger-encryption-simpler-identity-and-ne/4575935).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b1848178acb9a01eb13e4dc`) and completed in about 1 minute. The prompt excluded 148 cited source pages (14,026 characters) and added a request to list capabilities quoted from already excluded roundups.
- One monitor-style sweep ran through `parallel-cli search` (`search_8824ab89de7b0fa885ef688da067a43a`), using the monitor query from `search-terms/parallel-search-terms.md` in advanced mode with 3 keyword queries and an after-date of 17 November 2026. It returned 20 results: 18 matched cited source URLs, 1 was an uncited Microsoft Perception post and 1 was a Live News entry URL for an announcement already tracked.
- The Microsoft Perception additions came from the monitor sweep. The Azure Monitor and Azure HorizonDB additions came from two uncited posts in the deep research report, checked capability by capability against existing rows.
- All 4 source pages returned HTTP 200 and were read in full on 1 January 2027. The Microsoft Security Blog post on Microsoft Perception (already cited) also states that the Posture Prioritization Agent is generally available.
- No status change to an Ignite 2026 announcement since 31 December 2026 was confirmed. Foundry hosted agents on customers' own AKS remain in public preview (since 4 December 2026), and Copilot Code is still described on Microsoft Learn as rolling out gradually.
- Saved outputs under `research/parallel/2027-01-01/`; the candidates not added are listed in its `summary.md`. Updated `scripts/data.py`, `scripts/build.py`, `search-terms/parallel-search-terms.md` and `README.md`, and rebuilt the data files, `LLM.TXT` and `taxonomy/`.

## 31 December 2026, 09:20 GMT: run 21, Parallel deep research and monitor sweep

Added (2 announcements, total now 310, all from Ignite)
- Azure API Management (IGN26-AZ-086): Azure API Management Applications feature in public preview. Status: Public preview. Source: [Azure Integration Services Blog](https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194).
- Azure API Management (IGN26-AZ-087): Azure API Management Unified Model API generally available. Status: GA. Source: [Azure Integration Services Blog](https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b184817999feebfdc31851c`) and completed in about 1 minute 30 seconds. The prompt excluded 148 cited source pages (13,573 characters), with Tech Community boards grouped regardless of letter case.
- One monitor-style sweep ran through `parallel-cli search` (`search_31809446a32f83168e78d3fc4cb58fdf`), using the monitor query from `search-terms/parallel-search-terms.md` in advanced mode with 5 keyword queries. It returned 20 results: 17 matched cited source URLs and 3 were alternative pages covering announcements already in the catalogue.
- Deep research returned no new eligible announcement. Both additions came from comparing the monitor sweep's Azure API Management excerpt with the rows already citing that post.
- No status change to an Ignite 2026 announcement since 30 December 2026 was confirmed. The deep research report noted that Microsoft Learn describes Copilot Code as rolling out gradually, and that Foundry hosted agents on customers' own AKS remain in public preview.
- Saved outputs under `research/parallel/2026-12-31/`; the candidates not added are listed in its `summary.md`. Updated `scripts/data.py`, `scripts/build.py`, `search-terms/parallel-search-terms.md` and `README.md`, and rebuilt the data files, `LLM.TXT` and `taxonomy/`.

## 30 December 2026, 09:23 GMT: run 20, Parallel deep research and monitor sweep

Added (5 announcements, total now 308, all from Ignite)
- Azure Catalyst (IGN26-AZ-084): Azure Catalyst assessment for MongoDB deployments and container workloads. Status: Public preview. Source: [Azure Migration and Modernization Blog](https://techcommunity.microsoft.com/blog/azuremigrationblog/azure-catalyst-one-connected-agent-led-modernization-experience-across-apps-data/4573988).
- Azure Catalyst (IGN26-AZ-085): Azure Catalyst migration from VMware and Hyper-V to Azure Local with Trusted Launch. Status: Mixed: GA and public preview. Source: [Azure Migration and Modernization Blog](https://techcommunity.microsoft.com/blog/azuremigrationblog/azure-catalyst-one-connected-agent-led-modernization-experience-across-apps-data/4573988).
- Azure Firewall (IGN26-SEC-039): Azure Firewall Premium AI policy analysis and recommendations. Status: Announced; release stage not stated. Source: [Azure Networking Blog](https://techcommunity.microsoft.com/blog/azurenetworkingblog/secure-ai-secure-with-ai-introducing-the-next-chapter-of-azure-firewall-/4573399).
- Azure Firewall (IGN26-SEC-040): Azure Firewall Premium inline AI anti-malware and AI application protection. Status: Announced; release stage not stated. Source: [Azure Networking Blog](https://techcommunity.microsoft.com/blog/azurenetworkingblog/secure-ai-secure-with-ai-introducing-the-next-chapter-of-azure-firewall-/4573399).
- Azure Firewall (IGN26-SEC-041): Azure Firewall Premium prompt injection protection and network DLP with Microsoft Purview. Status: Announced; release stage not stated. Source: [Azure Networking Blog](https://techcommunity.microsoft.com/blog/azurenetworkingblog/secure-ai-secure-with-ai-introducing-the-next-chapter-of-azure-firewall-/4573399).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b184817b80f09406a19eb39`) and completed in about 1 to 2 minutes. The prompt excluded all 146 cited source pages (13,036 characters). Tech Community posts were grouped by board to keep the prompt under 15,000 characters.
- Deep research returned no new eligible announcement. The monitor sweep returned 20 previously cited pages.
- Two additional Parallel web searches ran: a dated follow-up sweep and a product-specific gap sweep. The gap sweep found both sources used for today's additions.
- No status change to an Ignite 2026 announcement since 29 December 2026 was confirmed on an official Microsoft page. According to the deep research report, Microsoft Learn describes Copilot Code as rolling out gradually; Foundry hosted agents on customers' own AKS remain in public preview since 4 December 2026.
- Saved outputs under `research/parallel/2026-12-30/`; the candidates not added are listed in its `summary.md`. Updated `scripts/data.py`, `scripts/build.py`, `search-terms/parallel-search-terms.md` and the out-of-date counts in `README.md`, and rebuilt the data files, `LLM.TXT` and `taxonomy/`.

## 29 December 2026, 09:30 GMT: run 19, Parallel deep research and monitor sweep

Added (8 announcements, total now 303, all from Ignite)
- Azure Arc (1): Google Cloud (GCP) connector generally available, and Kubernetes onboarding for Google Kubernetes Engine and Amazon EKS clusters through the multicloud connector in public preview. Source: Azure Arc Blog Ignite 2026 post (17 Nov 2026).
- Azure Arc (1): Essential Machine Management Day N operations in preview, and Azure Arc automatic agent upgrade generally available. Source: Azure Arc Blog Ignite 2026 post (17 Nov 2026).
- Azure Arc (1): TPM-backed identity and user-assigned managed identity for Arc-enabled servers in preview. Source: Azure Arc Blog Ignite 2026 post (17 Nov 2026).
- Hotpatch enabled by Azure Arc (1): now free for Windows Server 2025, with no separate SKU. Source: Azure Arc Blog Ignite 2026 post (17 Nov 2026).
- Azure Kubernetes Fleet Manager (1): GitOps deployments with the Flux extension across AKS and Arc-enabled Kubernetes in preview. Source: Azure Arc Blog Ignite 2026 post (17 Nov 2026).
- Azure Policy (1): enrollments and IP filtering in public preview, plus custom policy versioning, an open-source policy linter and Kubernetes governance updates (release stages not stated). Source: Azure Governance and Management Blog Ignite 2026 roundup (24 Nov 2026).
- Azure Service Groups (1): creating and managing Service Groups, their hierarchy and memberships generally available. Source: Azure Governance and Management Blog Ignite 2026 roundup (24 Nov 2026).
- Azure resiliency (1): regional resiliency in Azure Infrastructure Resiliency Manager in gated preview, starting with 15 services. Source: Reliability and Resiliency in Azure blog (17 Nov 2026).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b184817bfb651a643b1ed7f`) and completed in about 2 minutes. The prompt excluded all 143 source pages cited in `scripts/data.py` (14,310 characters, no truncation). It surfaced three uncited official Ignite posts (Azure Arc, Azure governance and Azure regional resiliency), each fetched and verified before adding rows.
- Two sweeps ran via `parallel-cli search` in advanced mode: the monitor query, and a dated follow-up and December status sweep limited to official domains (after 24 December 2026). The monitor sweep returned only cited official pages and third-party recaps; the follow-up sweep found no Ignite-related status change.
- Not added: Aspire 17 and Planner unified plans (the official posts do not mention Ignite), Azure Baseline Security Mode (already tracked; the governance roundup says public preview for Azure while the tracked post says private preview, so the status is left unchanged), and Copilot Code GA (Message Center MC1587361 seen only on a third-party archive).
- No status change to an Ignite 2026 announcement dated after 28 December 2026 was confirmed on an official Microsoft page.
- `scripts/build.py` run date and time are now 29 December 2026, 09:30 GMT. Its changelog list had tagged the run 13 entry with the current run date; that entry now carries its own date, 17 December 2026.
- Saved outputs under `research/parallel/2026-12-29/`, updated `scripts/data.py`, `scripts/build.py`, `search-terms/parallel-search-terms.md` and `CHANGELOG.md`. The repo workflow rebuilds `data/announcements.xlsx`, `data/announcements.csv`, `data/announcements.json`, `LLM.TXT` and `taxonomy/` from `scripts/data.py`.

## 28 December 2026, 09:22 GMT: run 18, Parallel deep research and monitor sweep

Added (5 announcements, total now 295, all from Ignite)
- Azure Database for MySQL (1): Premium SSD v2 managed disks in public preview, with storage capacity, IOPS and throughput configured independently, for the General Purpose and Memory Optimized V6 compute families. Source: Azure Database for MySQL Blog Ignite 2026 post (17 Nov 2026).
- Azure Cosmos DB (1): semantic reranker and full-text search BM25 score projection generally available. Sources: Azure Cosmos DB Blog posts (17 Nov 2026) and the Cosmos DB Ignite 2026 post.
- Azure Cosmos DB (1): Microsoft Embedding 1, a multimodal embedding model from the Azure Cosmos DB team and Microsoft Research, available through the Cosmos DB embeddings API. Sources: Azure Cosmos DB Blog (17 Nov 2026) and the Cosmos DB Ignite 2026 post.
- Azure Cosmos DB (1): throughput buckets generally available, capping the share of a shared container's throughput that a workload can consume. Sources: Azure Cosmos DB Blog (17 Nov 2026) and the Cosmos DB Ignite 2026 post.
- Azure Cosmos DB (1): Azure RBAC integration for data access through Access control (IAM), public preview coming mid-December 2026. Sources: Cosmos DB Ignite 2026 post (17 Nov 2026) and Azure Cosmos DB Year in Review (12 Dec 2026).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b1848178360e81a651f949b`) and completed in about 1 minute 30 seconds. The prompt excluded all 138 source pages cited in `scripts/data.py` (13,885 characters, no truncation). It surfaced the uncited Azure Database for MySQL Premium SSD v2 post; its other candidate, Azure Compute Spot plus, is already tracked.
- Five sweeps ran via `parallel-cli search`: the monitor query, a dated follow-up and December GA status sweep limited to official domains, a gap-area sweep, a year-in-review and December roundup sweep, and a Copilot Code GA and licensing sweep.
- The year-in-review sweep found the Azure Cosmos DB Year in Review (12 Dec 2026). Comparing its Ignite items with the cited Cosmos DB Ignite post showed four Ignite announcements that the existing bundled Cosmos DB row did not record.
- The Copilot Code roadmap check (571887) showed no change since 16 December (status remains Rolling out). No official Microsoft blog or Learn page announcing Copilot Code GA was found after 24 December 2026.
- No status change to an Ignite 2026 announcement dated after 24 December 2026 was confirmed on an official Microsoft page.
- `scripts/build.py` had kept the run date 17 December 2026, so rows added on 21 to 24 December carry first_seen 2026-12-17 and LLM.TXT said "Built: 2026-12-17". The run date and time are now 28 December 2026, 09:21 GMT; earlier rows were left unchanged.
- Saved outputs under `research/parallel/2026-12-28/`, updated `scripts/data.py`, `scripts/build.py`, `search-terms/parallel-search-terms.md` and `CHANGELOG.md`, and rebuilt `data/announcements.xlsx`, `data/announcements.csv`, `data/announcements.json`, `LLM.TXT` and `taxonomy/`.

## 24 December 2026, 09:25 GMT: run 17, Parallel deep research and monitor sweep

Added (2 announcements, total now 290, all from Ignite)
- Kubernetes Center (1): Multicluster update and insights (upgrade blockers and integrated Fleet Manager update runs), Monitoring insights (not-ready nodes, failed or pending pods and Container Logs or Managed Prometheus coverage gaps) and Fleet-backed Resource Placement planned for Ignite. Source: Azure Infrastructure Blog Ignite 2026 post (16 Nov 2026).
- Kubernetes Center / AI Manager on AKS (1): AI Manager on AKS preview for deploying catalogue models to new or existing AKS clusters with endpoint testing, deployment or namespace cost tracking and inference and GPU metrics. Source: Azure Infrastructure Blog Ignite 2026 post (16 Nov 2026).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b1848179470ce6cecfe2cce`) and completed in about 1 minute 30 seconds. The prompt excluded all 137 source pages cited in `scripts/data.py` (13,820 characters, no truncation).
- Four sweeps ran via the Parallel MCP `web_search` tool: the monitor query, a dated follow-up and December GA status sweep, a gap-area and year-in-review sweep, and a Copilot Code GA and licensing sweep.
- Deep research surfaced the uncited official Azure Infrastructure Blog post on Kubernetes Center at Ignite 2026 (`4569688`, 16 November 2026).
- The Copilot Code roadmap check (571887) showed no change since 16 December (status remains Rolling out). No official Microsoft blog or Learn page announcing Copilot Code GA was found after 23 December 2026.
- No status change to an Ignite 2026 announcement dated after 23 December 2026 was confirmed on an official Microsoft page.
- Saved outputs under `research/parallel/2026-12-24/`, updated `scripts/data.py`, `search-terms/parallel-search-terms.md` and `CHANGELOG.md`; pushing `scripts/data.py` triggers the GitHub Actions workflow to rebuild `data/announcements.xlsx`, `data/announcements.csv`, `data/announcements.json`, `LLM.TXT` and `taxonomy/`.

## 23 December 2026, 09:35 GMT: run 16, Parallel deep research and monitor sweep

Added (5 announcements, total now 288, all from Ignite)
- SQL Server Management Studio (SSMS) (1): GitHub Copilot Bring Your Own Model (BYOM) including Foundry Local, local Azure SQL Database container creation, Hot Exit and improved BACPAC/DACPAC wizards in preview, plus Fabric Database Hub integration including Fabric SQL database creation (GA). Sources: Azure SQL Dev Corner Ignite 2026 roundup (16 Nov 2026) and Microsoft SQL Year in Review (10 Dec 2026).
- MSSQL extension for Visual Studio Code (1): v1.48 Query Performance Dashboard (preview), Local-to-Cloud Deployment Wizard (public preview), Object Explorer Database Hub launch and Query Results Grid GA. Sources: Azure SQL Dev Corner (16 Nov and 10 Dec 2026).
- Data API builder and SqlPackage (1): Data API builder in-place redeploy and local CLI execution as an alternative to Docker, expanded Azure SQL Dev Hub preview, and SqlPackage 170.6 (previewed at Ignite, GA 24 Nov 2026). Sources: Azure SQL Dev Corner (16 Nov and 10 Dec 2026).
- Azure SQL (1): Managed Instance zone-redundant Next-gen General Purpose tier GA, PITR (>7 days) and LTR backup immutability (public preview) and Azure Migrate Runbooks (preview); Azure SQL Database regex dynamic data masking, AES TDE customer-managed keys and built-in fuzzy string matching GA, plus TDE scan suspend/resume, database-level managed identity, Fabric Activator alerts and Modernize CLI (App+DB). Sources: Azure SQL Dev Corner (16 Nov and 10 Dec 2026).
- SQL Server and Fabric SQL (1): SQL Server 2025 on Ubuntu 26.04 LTS and Arc-enabled SQL Server Best Practices Assessment v2 (public preview), SQL Server on Azure VMs in Germany's Delos Cloud, and Fabric SQL PITR for deleted databases and smaller max vCore options (GA). Sources: Azure SQL Dev Corner (16 Nov and 10 Dec 2026).

How the run went
- Deep research ran at high effort (pro processor) through `parallel-cli` (`trun_249f1a154b1848179ef9d0863273523c`) and completed in about 1 minute 30 seconds after synchronous Parallel MCP `web_research` timed out. The prompt excluded all 133 source pages cited in `scripts/data.py` (13,531 characters, no truncation).
- Four sweeps ran via the Parallel MCP `web_search` tool: the monitor query, a dated follow-up and status sweep, a gap-area sweep, and a Copilot Code GA and licensing sweep.
- Deep research surfaced the official Microsoft SQL Year in Review (10 December 2026), which led directly to the uncited official Ignite 2026 SQL roundup (`whats-new-across-microsoft-sql-at-microsoft-ignite-2026`).
- The Copilot Code roadmap check (571887) showed no change since 16 December (status remains Rolling out). No official Microsoft blog or Learn page announcing Copilot Code GA was found after 22 December 2026.
- No status change to an Ignite 2026 announcement dated after 22 December 2026 was confirmed on an official Microsoft page.
- Saved outputs under `research/parallel/2026-12-23/`, updated `search-terms/parallel-search-terms.md` and pushed `scripts/data.py` to trigger the GitHub Actions workflow rebuilding `data/announcements.xlsx`, `data/announcements.csv`, `data/announcements.json`, `LLM.TXT` and `taxonomy/`.

## 22 December 2026, 09:30 GMT: run 15, Parallel deep research and monitor sweep

Added (3 announcements, total now 283, all from Ignite)
- Azure Logic Apps (1): HL7 connector generally available for Logic Apps Standard in all production regions, MLLP connector in public preview for hybrid Standard workflows, new MSMQ connector in public preview, Data Mapper enhancements, Hybrid Logic Apps support for RKE2 and Red Hat OpenShift, and a unified dashboard for individual logic apps in public preview. Sources: Azure Integration Services Blog, What's new in Azure Logic Apps at Microsoft Ignite 2026, and the HL7 and MLLP post, both 17 Nov 2026.
- Microsoft Fabric (1): observability for Fabric Apps, with built-in platform health metrics and, in public preview, application telemetry that developers turn on and explore through a coding agent backed by Application Insights. Source: Azure Observability Blog, 17 Nov 2026.
- Microsoft Foundry (1): Browser Automation tool preview features added at Ignite, bring-your-own browser proxy, CAPTCHA management through Web Bot Auth, secret management and profile reuse (coming soon). Source: Microsoft Foundry Blog, 18 Nov 2026.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli (`trun_249f1a154b184817b17b36310f9d44b5`) and completed in about 2 minutes. The prompt excluded all 131 source pages cited in scripts/data.py (13,396 characters, no truncation). The run 14 prompt file turned out to be cut off mid-sentence before the exclusion list, so run 15 restored the full closing paragraph from the run 13 prompt.
- Five sweeps ran with parallel-cli search: the monitor query, a dated follow-up sweep (after 18 Dec), a gap-area sweep, a status sweep (after 19 Dec) and a Copilot Code GA check. The deep research surfaced the Logic Apps and Foundry Browser Automation posts; the monitor sweep surfaced the Fabric Apps observability post.
- The Copilot Code roadmap check (571887) showed no change since 16 December (status remains Rolling out). No official Microsoft blog or Learn page announcing Copilot Code GA was found.
- No status change to an Ignite 2026 announcement dated after 21 December 2026 was confirmed on an official Microsoft page.
- Every new row was verified on its official Microsoft page on 22 December 2026. Outputs are in research/parallel/2026-12-22/.
- Search terms: added Logic Apps HL7 MLLP MSMQ, Fabric Apps observability coding agent and Foundry browser automation proxy CAPTCHA, and noted that Ignite-day product posts not linked from the Book of News can still turn up in the monitor sweep weeks later.

Checked and not added
- Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights (Public Sector Blog, 21 Dec 2026): government cloud rollout update; GPT 6.2 Sol in Cowork for GCC is already covered, and the other rollouts have no explicit Ignite 2026 link.
- Partner Blog, 2026: Celebrating partner achievements (18 Dec 2026) and December 2026 Partner Center announcements: partner benefits at Ignite already covered; no new Ignite item.
- Azure SRE Agent FinOps plugin (Apps on Azure Blog, 19 Dec 2026): early preview, no Ignite 2026 link.
- Ignite 2026 recap: building AI agents that work with your team (Microsoft 365 Developer Blog, 16 Dec 2026), the Teams October to December 2026 roundup, the Viva Glint December newsletter and the Windows 365 November recap: already covered or no Ignite announcement.
- December entries on the Windows 365, Azure Virtual Desktop and Microsoft Fabric Learn what's-new pages: no Ignite 2026 link.

## 21 December 2026, 09:30 GMT: run 14, Parallel deep research and monitor sweep

Added (4 announcements, total now 280, all from Ignite)
- Azure Networking (1): first long-haul Hollow Core Fiber (HCF) route in the US connecting East US and East US 2 in Virginia (installation underway), alongside completion of the 15,000 km European HCF deployment and bidirectional transmission doubling route capacity. Source: Azure Networking Blog, 15 Dec 2026.
- Microsoft Entra (1): Entra PIM just-in-time sign-in to Azure VMs and Azure Arc-enabled Linux servers from My Access via Azure Bastion, RDP or SSH with Bastion session monitoring and disconnect (public preview, citing Ignite session BRK343), plus redesigned multi-role PIM policies at management group, subscription or resource group scope (limited preview). Source: Microsoft Entra Blog, 15 Dec 2026.
- Copilot Cowork (2): Accounting in Copilot Cowork generally available with new skills (status change); local browser actions in Microsoft Edge with admin site and user controls, projects in Cowork and Chat, and GPT 6.2 Sol in GCC hosted in Azure Government. Source: Microsoft Learn, What's new in Copilot Cowork, December 2026.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli (`trun_249f1a154b184817ab26bd18856e2cb8`) and completed in about 2 minutes 16 seconds. The prompt excluded all 128 source pages cited in scripts/data.py (12,880 characters, no truncation).
- Five sweeps ran in parallel: three Parallel MCP web searches (monitor, official follow-up, and gap-area/monthly roundups) plus two dated domain-limited parallel-cli sweeps (after 17 Dec and after 15 Dec 2026). The domain-limited follow-up sweep surfaced the Hollow Core Fiber post and the Copilot Cowork Learn what's-new page; the monitor sweep surfaced the Entra PIM deep dive.
- The Copilot Code roadmap check (571887) showed no change since 16 December (status remains Rolling out).
- Every new row was verified on its official Microsoft page on 21 December 2026. Raw outputs are in research/parallel/2026-12-21/.
- Search terms: added Hollow Core Fiber, Entra PIM Azure/Arc VM sign-in, redesigned PIM policies, Accounting in Cowork and Copilot Cowork local browser actions, and noted that Microsoft Learn product what's-new pages (such as learn.microsoft.com/en-us/copilot/cowork/whats-new) catch December GA transitions before blog posts appear.

Checked and not added
- Mistral Large 4 in Copilot Cowork (Frontier) and Grok generally available across Microsoft Copilot (Microsoft Copilot Blog, 15 Dec 2026): post-Ignite model release with no explicit Ignite 2026 link.
- Disable Preview Features on the Foundry Project API (Microsoft Foundry Blog, 18 Dec 2026) and Azure Monitor Trace Analytics (Azure Observability Blog, 17 Dec 2026): no Ignite 2026 link.
- Microsoft Ignite 2026: New Sentinel Connectors Announcement (App Assure, 17 Dec 2026): repost of the November 2026 Sentinel blog already covered.
- What's new in Azure Monitor at Ignite 2026 and What's new for Viva Engage at Microsoft Ignite 2026 (17 Nov 2026): capabilities already covered in existing rows.

## 17 December 2026, 09:40 GMT: run 13, Parallel deep research and monitor sweep

Added (6 announcements, total now 276, all from Ignite)
- Microsoft Perception (1): Perception MCP server generally available for GitHub Copilot CLI, VS Code, Microsoft Foundry, Logic Apps, ChatGPT and Claude (status change). Source: Microsoft Perception blog, 15 Dec 2026.
- Microsoft Agent 365 (1): Entra Agent ID for agents synced from 11 connected platforms, rolling out and completing in December 2026, with the guided setup in preview. Source: Agent 365 blog, 16 Dec 2026.
- Microsoft Intune (1): software compliance policy for Windows in public preview and Enterprise App Management automatic updates GA (status change). Source: Microsoft Intune blog, What's new in Microsoft Intune, December, 15 Dec 2026.
- Windows 11 (3): pure post-quantum key exchange and authentication in the Windows TLS stack; Windows passwordless sign-in updates (Windows Hello, web sign-in for hybrid joined devices, security key management); IAKerb, remote lock, BitLocker TPM and PIN for standard users and the Pluton Key Storage Provider, both in Windows Insider preview. Sources: Windows Experience Blog, Windows security at Ignite 2026, 17 Nov 2026, and the linked Windows IT Pro and Microsoft Security Community Blog posts.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli and completed in about 2 minutes. The prompt excluded all 122 source pages cited in scripts/data.py (12,824 characters, no truncation). It found the Windows security Ignite post, not cited before, which led to the post-quantum TLS and passwordless posts.
- The monitor sweep (after 16 Dec 2026) found the Intune December update. The status sweep (after 16 Dec 2026) returned GitHub changelog items with no Ignite link. The follow-up sweep limited to Microsoft and GitHub domains (after 11 Dec 2026) found the Perception MCP server GA and Agent 365 connected platforms posts.
- The Copilot Code roadmap check (571887) showed no change since 16 December.
- Every new row was checked on its official page on 17 December 2026. Raw outputs are in research/parallel/2026-12-17/.
- Search terms: added Perception MCP, connected platforms, Intune compliance and Windows security terms, and noted that following the aka.ms links in a product-area Ignite post finds detailed follow-up posts.

Checked and not added
- GitHub Copilot in Xcode GA, MCP Apps in the GitHub Copilot app and on-demand secret scanning in VS Code Chat (15 and 16 Dec): no stated Ignite link.
- Teams developer recap (16 Dec) and the Command Line post on Foundry continuous improvement (11 Dec): already covered by existing rows.
- Windows 365 admin alerting in GCC and GCC High, Mistral Large in Cowork and Learning Agent personalisation: no stated Ignite link.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.
- Copilot Code: roadmap shows Rolling out, but no blog or Learn page announcing GA yet.

## 16 December 2026, 09:25 GMT: run 12, Parallel deep research and monitor sweep

Added (10 announcements, total now 270, all from Ignite)
- Azure Boost (3): Boost on every new VM series, 400 Gbps on Esv7 and Edsv7 and Dnsv6 network-optimized VMs in preview; Guest RDMA on general-purpose VMs in public preview; Compute Disk Cache with Automatic Cache Bypass (private preview Q1 2027) and the protected I/O showcase. Source: Azure Compute Blog, What's New in Azure Boost, Ignite 2026, 15 Dec 2026.
- Azure Document Intelligence and Content Understanding (2): one product in Foundry with a Content Understanding CLI in preview; data zone and global processing and newer GPT models GA, with Advanced Contextualization updates in preview. Source: Microsoft Foundry Blog, 11 Dec 2026.
- GitHub Copilot (1): code review Adaptive and Max effort, Secret Protection AI Scan, dependency and licence scans GA (status change). Source: GitHub changelog, 15 Dec 2026.
- Azure Linux (1): Azure Linux 4 GA for VMs and container images. Sources: Linux and Open Source Blog, 17 Nov 2026, and Partner Blog, 10 Dec 2026.
- Azure Databricks (2): Genie One plugin for Copilot and Cowork and the Genie app in Teams; Genie Ontology with Microsoft IQ and Genie agents in the Microsoft 365 agent registry (status not stated). Source: Azure Databricks blog, 17 Nov 2026.
- Copilot Code (1): Microsoft 365 roadmap 571887 moved from In development to Rolling out, GA ring December 2026 (status change). Source: Microsoft 365 roadmap, 16 Dec 2026.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli and completed in about 2 minutes. The prompt excluded all 115 source pages cited in scripts/data.py (12,264 characters, no truncation) and added a line asking for Azure Blog product-area roundups and product-group boards. It found the Azure Databricks Ignite post, not cited before.
- The monitor sweep (after 15 Dec 2026) found the Azure Boost Ignite post. The status sweep (after 15 Dec 2026) found the GitHub code review GA. A third, follow-up sweep limited to Microsoft and GitHub domains (after 10 Dec 2026) found the Document Intelligence and Content Understanding post and the partner blog that led to Azure Linux 4.
- The Copilot Code roadmap check through the Microsoft Release Communications connector showed the status change to Rolling out.
- Every new row was checked on its official page on 16 December 2026. Raw outputs are in research/parallel/2026-12-16/.
- Search terms: added Azure Boost, Document Intelligence, Azure Linux, Databricks and code review terms, and noted that a domain-limited follow-up sweep worked well.

Checked and not added
- Defender attack surface graph for AI agents (15 Dec, public preview): no stated Ignite link.
- Entra PIM post (15 Dec), Foundry observability walkthrough (15 Dec), Azure Blog FinOps recap (14 Dec) and the App Service standup recap (10 Dec): already covered by existing rows.
- Power BI December feature summary, GitHub Copilot computer use in cloud sessions and GitHub data residency in India and Brazil: no Ignite link.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.
- Copilot Code: roadmap shows Rolling out, but no blog or Learn page announcing GA yet.

## 15 December 2026, 09:35 GMT: run 11, Parallel deep research and monitor sweep

Added (9 announcements, total now 260, all from Ignite)
- Azure Storage (9): Azure Blob Storage Turbo tier, Blob over RDMA, accelerated listing and session-based authentication; Distributed Accelerator for Cloud Storage, AzureBlobBackend for LangChain Deep Agents and Blob mounts in Container Apps sandboxes; Storage Discovery capacity insights and Storage Actions Mock Run; Azure Managed Lustre at 120 PiB with online expansion GA; Azure Data Lake Storage vectored read; Azure Disks fault domains, instant restore and immutable snapshots; Azure Files Scale Performance, NFS on Standard HDD and SMB metadata caching; Azure NetApp Files breakthrough mode GA and extra-large volumes; NAS assessment in Azure Catalyst. Source: Azure Blog, Azure Storage Ignite 2026 roundup, 9 Dec 2026.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli and completed in 3 minutes. The prompt excluded all 114 source pages cited in scripts/data.py; shortening the URL list kept it to 11,943 characters, so nothing was truncated this time. It found 4 official posts not cited before, all overlapping existing rows, and no officially confirmed status change after 14 December.
- The monitor sweep (after 14 Dec 2026) returned 20 pages with no new Ignite-linked items. The status sweep (after 14 Dec 2026) was mostly third-party, but one write-up led to the official Azure Storage roundup that gave all 9 rows.
- Every new row was checked on its official page on 15 December 2026. Raw outputs are in research/parallel/2026-12-15/.
- Search terms: added storage and status-change terms, and noted that the shortened URL list worked and that third-party write-ups in the status sweep are useful leads to official posts.

Checked and not added
- Copilot Code GA: still no public official confirmation; roadmap 571887 unchanged (In development, GA December 2026).
- Plugin for Microsoft Foundry GA in the GitHub Copilot app (14 Dec) and the December Copilot Cowork Learn items: no stated Ignite link.
- Intune local AI agent guide, enhanced Copilot in Viva Engage, the Teams quarterly roundup, Windows 365 Direct Stream and Decision-1.1 image input: already covered by existing rows.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.

## 14 December 2026, 09:35 GMT: run 10, Parallel deep research and monitor sweep

Added (10 announcements, total now 251: 9 from Ignite and 1 adjacent)
- Microsoft 365 Copilot (2): compliant web search, GA Q1 2027 for commercial and Q2 2027 for GCC and GCC High; Copilot for government, with Edit with Copilot shipped to GCC, GCC High and DoD, updated models and Auto, and Cowork coming soon to GCC High. Sources: Microsoft Copilot Blog, 8 Dec 2026, and Public Sector Blog, 19 Nov 2026.
- Microsoft Agent 365 (1): tool governance for Copilot and Cowork, now GA (status change). Source: Microsoft Copilot Blog, 8 Dec 2026.
- Microsoft Purview (1): retention and deletion for Copilot memory (GA), built-in sensitive information type accuracy (January 2027), DLP policy tips with URLs (public preview January 2027) and excluding external-sender email from grounding (public preview). Source: Microsoft Copilot Blog, 8 Dec 2026.
- Microsoft Copilot Studio (1): memory GA, agent accounts in Frontier preview, MCP apps, msagent CLI and the Power Platform Admin plugin in Cowork in preview (status change). Source: Microsoft Copilot Blog, 9 Dec 2026.
- Microsoft Sentinel (1): connector builder agent in VS Code GA (status change). Source: Microsoft Security Community Blog, 8 Dec 2026.
- Azure Elastic SAN (1): Elastic SAN Next Generation in public preview. Source: Azure Storage Blog, 17 Nov 2026.
- Power BI (1): semantic views on Apache Ossie and Power BI Desktop for Apps (public preview). Source: Power BI Updates Blog, 17 Nov 2026.
- GitHub Copilot (1): Copilot Fusion on github.com, Visual Studio and GitHub Mobile beta, with new models. Source: GitHub changelog, 17 Nov 2026.
- Adjacent (1): Copilot connector write actions GA, connectors in Work IQ and the ServiceNow connector. Source: Copilot Connectors Update November 2026, 10 Dec 2026.

How the run went
- Deep research ran at high effort (ultra processor) through parallel-cli as an asynchronous task and completed in about 13 minutes. The prompt excluded the 104 source pages already cited in scripts/data.py (the CLI cut the prompt at 15,000 characters, dropping the last one or two URLs), asked for status changes since 8 December and named Copilot Code GA as an example. It found 6 official follow-up posts not cited before and no officially confirmed preview-to-GA change dated after 8 December.
- The monitor sweep (after 8 Dec 2026) returned 20 pages, 4 of them official posts not cited before. The status sweep (after 8 Dec 2026) found the Sentinel connector builder GA and the Copilot Code GA Message center lead.
- Every new row was checked on its official page on 14 December 2026. Raw outputs are in research/parallel/2026-12-14/.
- Schema: added "Adjacent (November 2026 Copilot Connectors update)" to the ignite_scope values in metadata/schema.json and the taxonomy.

Checked and not added
- Copilot Code GA: Message center MC1587361 (10 Dec) describes a phased rollout from mid-December 2026 (Standard Release) and mid-January 2027 (Deferred Release), but the only public copy is a third-party archive. Roadmap 571887 still shows GA December 2026 and In development, and the Learn overview still says Frontier. To be added once a public official page confirms it.
- Dynamics 365 ERP deep dive (overlaps an existing row), Web IQ Commerce, December GitHub changelog items, Azure Monitor ingestion ID GA, Fabric data agent topics and Visual Studio 18.13: no stated Ignite link or already covered.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, Teams and most industry solutions: still no official Ignite post found.

## 8 December 2026, 10:15 GMT: run 9, Parallel deep research and monitor sweep

Added (10 announcements, total now 241, all from Ignite)
- Microsoft Foundry (1): hosted agents on your own AKS cluster in public preview (status change). Source: Microsoft Foundry Blog, 7 Dec 2026.
- Copilot Code (1): preview for Windows Insiders in the United States and Canada (status change). Source: Windows Insider Blog, 4 Dec 2026.
- Work IQ (1): people and org context, Workforce Intelligence plugin for Cowork and Workforce Insights Agent (Frontier). Source: Microsoft Copilot Blog, 16 Nov 2026.
- Azure Database for PostgreSQL (2): Ultra Disk, SSD v2 autogrow, Chaos Studio zone-down and private endpoint migration (GA), immutable and long-term backups (preview); PostgreSQL 19 and Citus CDC (preview), diskless SKUs and v7 SKUs (coming soon). Source: Microsoft Blog for PostgreSQL, 17 Nov 2026.
- Azure Virtual Machines (1): Mv4 Medium Memory (GA), Mbv4 (public preview) and Mv4 with CXL (private preview). Source: SAP on Microsoft blog, 17 Nov 2026.
- Microsoft and SAP (1): Sentinel for SAP SuccessFactors, ISOC SAP pricing, Azure Backup for SAP HANA scale-out (preview) and ABAP in VS Code. Source: SAP on Microsoft blog, 17 Nov 2026.
- Azure governance (2): Machine Configuration hub and baseline remediation (public preview); Azure Resource Manager MCP server write, deployment and cost tools with experimental Skills. Source: Azure Governance and Management Blog, 13 and 16 Nov 2026.
- Azure App Service (1): geo-redundancy, Markdown for Agents and plan start and stop (public preview), .NET 11 and Python 3.15 GA. Source: Apps on Azure Blog, 17 Nov 2026.

Updated
- Azure Workload Center for Oracle and SAP: status set to limited preview, with the 11 SAP preview regions and no product fee during the preview.

How the run went
- Deep research ran at high effort (ultra processor) through parallel-cli and completed in about 15 minutes. The prompt excluded the 94 source pages already cited in scripts/data.py, asked for status changes since 7 December and named the areas still marked as gaps. It found 7 official product-team Ignite posts not cited before and confirmed no status change after 7 December on an official page.
- The monitor sweep (after 5 Dec 2026) returned 20 pages, 1 of them an official Ignite post not cited before. The status sweep (after 4 Dec 2026) found the two dated status changes.
- Every new row was checked on its official page on 8 December 2026. Raw outputs are in research/parallel/2026-12-08/.

Checked and unchanged
- HorizonDB native Terraform GA (third-party claim only), the Teams October to December roundup, Viva Glint, Intune and financial services follow-ups: no separately dated Ignite announcement.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, Teams and most industry solutions: still no official Ignite post found.

## 7 December 2026, 10:00 GMT: run 8, Parallel deep research and monitor sweep

Added (14 announcements, total now 231: 10 from Ignite and 4 adjacent)
- Azure SRE Agent (1): Grafana, Azure CLI and connector triggers (public preview) and Slack (private preview). Source: What's new in Azure SRE Agent at Ignite 2026, 17 Nov 2026.
- Azure Arc (1): portal updates including the Configuration Manager connector, Machine Inventory, VM Applications (public preview), Azure File Sync setup and Security Baselines (preview), ESU enrolment through the multicloud connector, Upgrade Insights and Quick Machine Recovery. Source: Azure Arc Blog, 1 Dec 2026.
- Azure IoT and Azure Local (2): physical AI updates for IoT Operations and IoT Hub, with an MCP server and gateway and an inference connector in preview; Azure Local multitenancy (coming soon), multi-GPU inference and confidential GPUs (coming soon to public preview). Source: Azure blog, 2 Dec 2026.
- Microsoft Entra (4): MCP firewall and agentic traffic controls in Global Secure Access (public preview); Agent ID lifecycle policies and Conditional Access for Windows 365 for Agents (GA); Privileged Identity Management expansion (public preview, custom extensions GA); Conditional Access policy plans (public preview). Source: Entra Ignite post, 17 Nov 2026, and the December Entra roundup, 3 Dec 2026.
- Microsoft Perception (1): Identity Risk Reduction Agent and Reduce exposure risk playbook (public preview). Source: December Entra and security roundups, 3 Dec 2026.
- Microsoft Marketplace (1): private offer requests, one-step purchase, future-dated agreements and two new markets (available), 16-currency pricing (coming soon) and multi-vendor offers (early 2027). Source: Microsoft Partner blog, 19 Nov 2026.
- Adjacent (4): Intune CIS audit for Windows devices (preview), from the December security roundup; Dataflow Gen2 updates, Fabric data agents and Fabric Data Engineering previews, from the Fabric November 2026 feature summary.

How the run went
- Deep research ran at high effort (ultra processor) through parallel-cli as an asynchronous task and completed in about 15 minutes. The prompt excluded the 87 source pages already cited in scripts/data.py and asked for status changes since 2 December, December GA of Ignite previews, Learn "What's new" pages and roadmap or Message center posts. It returned 3 official posts with Ignite links that had not been cited and confirmed no preview-to-GA change dated 3 to 7 December.
- The monitor sweep (Parallel web search, advanced mode, after 2 Dec 2026) returned 20 pages, 2 of them official sources not cited before. A second status sweep (after 1 Dec 2026) found 4 more official posts dated 1 to 4 December.
- Every new row was checked on its official page on 7 December 2026. Raw outputs are in research/parallel/2026-12-07/.
- Schema: added "Adjacent (Fabric November 2026 feature summary)" and "Adjacent (December 2026 security roundup)" to the ignite_scope values in metadata/schema.json and the taxonomy.

Checked and unchanged
- No status changes for existing rows. The Foundry bring-your-own AKS Learn page (updated 3 Dec) says preview, in line with the existing row.
- Windows 365 November recap, Azure AI Gateway GA, Azure Monitor agent observability and the SRE Agent Container Apps post were already covered.

Known gaps
- Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, and most industry solutions: still no official Ignite post found.

## 2 December 2026, 10:15 GMT: run 7, Parallel deep research and monitor sweep

Added (15 announcements, total now 217: 14 from Ignite and 1 adjacent)
- Azure Virtual Machines (6): VM adaptive placement (public preview); compute templates (limited preview); DHasv8, DHalsv8 and EHasv8 AMD Venice VMs (preview) and Ebsv6 and Ebdsv6 VMs (GA); Spot Plus and DT VMs (announced, DT VMs by sign-up); Metadata Security Protocol (GA) and Periodic Assessment for scale sets in Azure Update Manager (public preview); Azure Compute Gallery Soft Delete (GA) and Windows Remote Recovery for Azure VMs (public preview). Source: Azure Compute Ignite post, 20 Nov 2026, and the linked product posts.
- Azure Compute Fleet, Azure Container Instances and Azure resiliency (3): IBM Spectrum integrations, Azure Bulk Actions and Direct Virtualization for OpenShift on Azure; serverless sandboxes in ACI (public preview) and Quick Attach/Detach (limited preview); Azure Infrastructure Resiliency Manager GA with resiliency agent and Azure Backup Region of Choice. Source: Azure Compute Ignite post.
- Azure confidential computing (1): AMD Turin v7 confidential VMs (gated preview), confidential VM migration and large OS-disk encryption (GA), TDX Connect showcase and Project Nova demonstration. Source: What's new in Azure confidential computing, Ignite 2026, 17 Nov 2026.
- Azure Logic Apps (1): Logic Apps Automation preview refresh with new built-in connectors, templates, a refreshed designer, Decision actions (public preview), VNet integration and new hosting, rolling out to most Azure public regions. Source: Azure Integration Services Blog, 17 Nov 2026.
- GitHub Copilot (1): JetBrains Ignite releases with cloud sandbox, remote access, browser use and on-device voice dictation in public preview; support for JetBrains IDE 2025.2 ended. Source: GitHub changelog, 17 Nov 2026.
- Microsoft Copilot Studio (1): customer conversation harness and agent sharing GA; command-line tools, Copilot Studio MCP and agent creation from Cowork and Code in public preview. Source: Copilot Studio blog, 18 Nov 2026.
- Microsoft Defender (1): zero-day and emerging threats experience in threat intelligence (public preview). Source: Microsoft Security Community Blog, 17 Nov 2026.
- Adjacent, partner offers (1): Microsoft 365 E7 AI Activation Offer and Copilot in 30 trial extension to 31 Mar 2027, with a new trial SKU required from 1 Dec 2026. Source: AI Business Solutions partner Ignite recap, 19 Nov 2026.

How the run went
- Deep research ran at high effort (ultra processor) through parallel-cli as an asynchronous task and completed in about 20 minutes. The prompt excluded the 77 source pages already cited in scripts/data.py and asked for status changes since 1 December, monthly product roundups and GCC or GCC High rollouts. It returned 5 official posts not cited before and 7 secondary-only date leads.
- The monitor sweep (Parallel web search, advanced mode, after 30 Nov 2026) returned 20 pages, including 2 official sources not cited before; the Azure Compute Ignite post alone gave 10 rows.
- Every new row was checked on its official page on 2 December 2026. Raw outputs are in research/parallel/2026-12-02/.
- Schema fix: added "Adjacent (November Copilot feature roundup)", used since run 6, to the ignite_scope values in metadata/schema.json and the taxonomy.

Checked and unchanged
- No status changes found for existing rows. No official source confirmed a preview-to-GA move on 1 or 2 December.
- Foundry human-in-the-loop evaluation, Business Central and Copilot Business bundles, Copilot Studio Agent Accounts, Maia 300, Cobalt 200, VR72 and Confidential Clean Rooms were already covered.

Known gaps
- Security Copilot, Power Automate, Power Pages, Exchange Online, Teams end-user features and industry solutions beyond Dragon Copilot: still no official Ignite post found.

## 1 December 2026, 09:45 GMT: run 6, Parallel deep research and monitor sweep

Added (13 announcements, total now 202: 8 from Ignite and 5 adjacent)
- Microsoft Agent 365 (1): stream GitHub Copilot activity into Agent 365 for review alongside other AI workloads (available now for GitHub Enterprise Cloud with Enterprise Managed Users). Source: GitHub changelog, 17 Nov 2026.
- Azure DocumentDB (2): full-text search (public preview); query from any node GA and fine-grained role-based access control (public preview). Source: What's new in Azure DocumentDB at Microsoft Ignite 2026, 17 Nov 2026.
- Microsoft Foundry (1): hosted agent network egress controls, resilient execution for long-running jobs and configurable idle timeout GA; Temporal integration planned for early 2027. Source: Foundry hosted agents post, 18 Nov 2026.
- Microsoft Perception (2): SOC agent updates (Triage Agent coverage, Okta, AWS and Salesforce signals, threat intelligence to detections); web app pen testing, MDASH code scanning, AI Readiness Initiatives, APIs and MCP, and cost dashboards. Release stage per feature is not stated. Source: What's new with Microsoft Perception at Ignite 2026, 17 Nov 2026.
- Copilot Cowork (1): generally available in GCC from 18 Nov 2026, GCC High to follow in December (tentative). Source: Public Sector Blog, 18 Nov 2026.
- Copilot Workspaces (1): suggested Workspaces, recent activity and Work IQ memory, Frontier now and worldwide in December. Source: What's New in Microsoft Copilot, November 2026.
- Adjacent, from the November Copilot feature roundup (5): Teams intelligent call delegation (public preview) and consecutive interpretation; admin-led Copilot onboarding (Frontier December, worldwide January 2027); Microsoft 365 Insights Agent; HR Documents and Policies plugin for Cowork and Word; Copilot in PowerPoint Brand Kit management, logos and new sources. These are marked adjacent because they were released in November rather than announced on the Ignite stage.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli as an asynchronous task and completed in 6 minutes 46 seconds; no fallback was needed. The prompt excluded the 71 source pages already cited in scripts/data.py. It returned 2 confirmed new items, 2 overlap-sensitive Foundry posts and a pointer to the November Copilot roundup.
- The monitor sweep (Parallel web search, advanced mode, after 17 Nov 2026) returned 20 pages; none gave new announcements. One news.microsoft.com Windows security URL redirects to the Windows Ignite post already cited.
- Every new row was checked on its official page on 1 December 2026. Raw outputs are in research/parallel/2026-12-01/.

Checked and unchanged
- No status changes found for existing rows. No official source confirmed a preview-to-GA move after 30 November.
- Foundry browser automation, Azure DocumentDB on Azure Arc and Azure Local, Cosmos DB Shell and managed MCP server, Office in Copilot and Cowork Auto and proactive suggestions were already covered.

Known gaps
- Security Copilot, Power Automate, Power Pages, Copilot Studio, Exchange Online and industry solutions beyond Dragon Copilot: still no official Ignite post found.

## 30 November 2026, 09:45 GMT: run 5, Parallel deep research and monitor sweep

Added (30 announcements, total now 189)
- Azure Monitor (5): agent observability in Application Insights (external agents GA, fleet view public preview, per-agent cost private preview); protected tables, PII redaction and cross-agent debugging (public preview); OpenTelemetry onboarding and AKS control plane metrics GA; Azure Observability skills plugin for coding agents (public preview); pipeline additions and enhanced data transformations (public preview). Source: Azure Monitor Ignite post, 17 Nov 2026.
- Microsoft Foundry (6): Foundry Dev Pack and CLI (azd ai) GA; Managed Compute GA; Insights, multi-turn evaluation and external-agent registration GA; Fleet, Operations and Compliance views (public preview); agent controls (public preview) and guardrails with custom rules (private preview); FinOps cost views and cost controls (public preview). Source: What's new in Microsoft Foundry, Ignite 2026, 24 Nov 2026.
- Microsoft Purview (2): recurring classification refresh (public preview January 2027) and unified classification management (public preview); auto-labelling scalability improvements GA. Source: Purview data security post, 17 Nov 2026.
- Windows 365 and Windows App (4): monitoring and reporting platform GA in Intune; Reserve licence stacking (private preview December 2026), Flex Shared snapshot reset and Cloud Apps publishing; Windows App in-session connection experience (public preview); Windows 365 Link and Logitech bundle and Webex and Zoom VDI plugins (preview December 2026). Source: Windows 365 Ignite post, 17 Nov 2026.
- Azure Kubernetes Service and Fleet Manager (7): managed GPU node pools GA; confidential VM node pools with Azure Container Linux GA; node auto-provisioning, pod eviction on freeze and autorepair; managed StandardV2 NAT gateway GA; Fleet Manager cross-cluster networking and safe updates GA; Pod Snapshot and kata sandboxing (preview); AKS desktop previews. Source: AKS Ignite post, 17 Nov 2026.
- Azure Container Apps (4): Sandboxes GA; Express GA; interactive debugging with Azure SRE Agent (preview); Azure Migrate target. Source: Azure Container Apps Ignite post, 17 Nov 2026.
- Fabric Data Warehouse (2): metadata sync and custom SQL pools GA, on-demand billing preview; Warehouse Clones and Live Query Troubleshooting (limited preview). Source: Fabric Data Warehouse Ignite post, 17 Nov 2026.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli as an asynchronous task and completed in 5 minutes 16 seconds; no fallback was needed. Excluding the 64 source pages already cited, instead of pointing it at LLM.TXT, worked: it returned 6 official product posts not cited before, which gave 24 of the new rows.
- The monitor sweep (Parallel web search, advanced mode, after 17 Nov 2026) returned 20 pages; 2 official pages were new (Azure Monitor and Foundry hosted agents). Verifying the Foundry items surfaced the Foundry "What's new" roundup of 24 November, which gave 6 rows.
- Every new row was checked on its official page on 30 November 2026. Raw outputs are in research/parallel/2026-11-30/.

Checked and unchanged
- No status changes found for existing rows.
- Purview DLP for Copilot and local agents, Windows 365 admin assistant and MAM, AKS Agent Sandbox and Foundry on AKS were already covered. Items with no release status on the official page were not added.

Known gaps
- Security Copilot and industry solutions beyond Dragon Copilot: still no official Ignite announcement found.
- Teams (beyond the developer post), Power Automate, Power Pages and Copilot Studio: no further official Ignite posts found.

## 24 November 2026, 09:45 GMT: run 4, Parallel deep research and monitor sweep

Added (15 announcements, total now 159)
- SharePoint, Microsoft 365 Backup, Entra and Purview (10): SharePoint Governance Hub (admins GA December 2026, site owners public preview); restricted access for apps and agents and agentic user collaboration limits; App Intelligence and Content Events; automated file-level archive and inactive file policy; storage pay-as-you-go meter (GA January 2027) and tenant-wide version trimming; Multi-Geo default geo move; Agent rewind (private preview); Teams Channel Backup (private preview) and longer backup retention (GA); Entra Backup and Recovery Premium (public preview); information barriers Teams Explicit Mode and Agent Builder sharing. Source: SharePoint content governance post, 17 Nov 2026.
- Microsoft Foundry (2): Toolboxes with skills, Web IQ web search and Snowflake, MongoDB and Databricks in the catalogue; voice agents GA with GPT Live 1 and Microsoft Realtime Flash 1. Sources: Microsoft Foundry Blog and Tech Community, 18 Nov 2026.
- Frontier Tuning (1): private preview expands with a GitHub Copilot plugin, CLI and APIs and publishing to Cowork. Source: Microsoft 365 Developer Blog, 18 Nov 2026.
- Dynamics 365 (1): Dynamics 365 ERP and Copilot Cowork in Business Applications in Work IQ (public preview). Source: Dynamics 365 blog, 18 Nov 2026.
- Azure Managed Redis (1): migration tooling, caching guidance and keyspace notifications GA; shard-level metrics and IP filtering public preview. Source: Azure Managed Redis Ignite post, 17 Nov 2026.

Status changes
- Business applications in Work IQ: public preview to GA (18 Nov 2026).
- SharePoint Admin Agent: Announced to GA; Agent Access Heatmap GA December 2026.
- Azure Managed Redis Redis 8 and agent kit: preview confirmed as public preview.

How the run went
- Deep research ran at high effort (pro processor) through parallel-cli as an asynchronous task and completed in about 6 minutes; no fallback was needed. It returned only items already in the data, but showed Azure Confidential Clean Room and Flex nodes for AKS were missing from two summaries, now fixed.
- The monitor sweep (Parallel web search, advanced mode, after 17 Nov 2026) returned 20 official pages; 6 had not been cited before and gave all 15 new rows.
- Every new row was checked on its official page on 24 November 2026. Raw outputs are in research/parallel/2026-11-24/.

Fixes
- last_updated now changes when a row's status, source or summary changes.
- Spreadsheet change log tab now shows the right dates for runs 1 and 2.

Known gaps
- Security Copilot and industry solutions beyond Dragon Copilot: still no official Ignite announcement found.
- Teams real-time transcripts: still third-party only. Teams Channel Backup is now confirmed by Microsoft and added.

## 23 November 2026, 09:45 GMT: run 3, Parallel deep research and monitor sweep

Added (13 announcements, total now 144)
- Microsoft Foundry (2): browser automation, computer use and A2A tool GA, with Work IQ and Fabric IQ integrations in preview; hosted agents scale and enterprise controls (shared subnet IPs GA, other controls in public preview). Source: Microsoft Foundry Blog, 18 Nov 2026.
- Azure API Management (3): Azure AI Gateway GA as a standalone service; Agent 365 integration with API Management and AI Gateway GA; Premium v2 in 35 Azure regions. Source: Azure API Management Ignite post, 17 Nov 2026.
- Azure Functions (4): Managed Connectors GA; Durable Task Scheduler and Durable Extension for Microsoft Agent Framework (GA and preview); hosted skills, agent bindings, Canvas and Skills (public preview); Go and .NET 11 GA, Python 3.15 and Node.js 26 in preview. Source: Azure Functions Ignite post, 17 Nov 2026.
- Microsoft Intune (1): Vulnerability Remediation Agent (limited public preview). Source: Intune Ignite post.
- SharePoint (1): Work IQ context enhancements (public preview from November). Source: SharePoint and OneDrive Ignite post.
- Edge for Business (1): writing assistance and Journeys (preview). Source: Edge for Business Ignite post, 17 Nov 2026.
- Microsoft Sentinel (1): automation audit logs and Data and Connectors overview (public preview), ingest-time normalisation (public preview December 2026), Connector Builder Agent (GA by end of November). Source: Sentinel Ignite post, 16 Nov 2026.

How the run went
- Deep research was requested at high effort and timed out at the Parallel MCP connector. It completed at medium effort with the same prompt.
- The monitor sweep (Parallel web search with the monitor query) returned 10 official pages; 4 had not been cited before and gave 10 of the new rows.
- Every new row was checked on its official page on 23 November 2026. Raw outputs are in research/parallel/2026-11-23/.

Checked and unchanged
- No status changes found for existing rows.
- Edge Cowork agentic browsing and the Entra MCP Server for IT admins were already covered by existing rows. SharePoint Knowledge Base and Copilot in SharePoint GA were released in October, before Ignite, so they were not added.

Known gaps
- Security Copilot and industry solutions beyond Dragon Copilot: still no official Ignite announcement found.
- Edge interactive brief and Microsoft 365 Resources for Agents in Foundry: no release status on the official page, so not added.

## 23 November 2026, 09:00 GMT: run 2, post-event update

Added (11 announcements, total now 131)
- Microsoft Teams (3): Agentic Users (public preview); agent threads, plans and steps, HTML widgets and socket mode (public preview); streaming and extended Markdown for agents (available now). Source: Microsoft 365 Developer Blog, 17 Nov 2026.
- Viva Engage (4): Community Agent updates (public preview); Communities in Teams (GA); communication plans (private preview); Engage plugin and 17 skills for Copilot Cowork. Source: Viva Engage Tech Community post, 17 Nov 2026.
- Power Platform (4): Copilot in canvas apps (GA, November 2026); business applications in Work IQ (public preview); hybrid authoring with agents through MCP servers; quality and maker improvements. Source: Power Platform blog, 18 Nov 2026, and the October/November feature update.

Checked and unchanged
- The live news blog (shows the keynote entries only) and the Book of News: every Book of News item was already in the data. No status changes found.

Fixes
- Ids and first_seen dates are now carried over from the previous data/announcements.json, so adding rows no longer renumbers existing ids.
- README count tables refreshed; taxonomy product lists regenerate from data.py (new products: Viva Engage, Power Apps, Power Platform).
- Spreadsheet is rebuilt by the GitHub Actions workflow (build.yml) on push to scripts/.

Known gaps
- No Ignite-dated official post found for Security Copilot. The Learn what's-new page has no Ignite entries yet.
- Teams Channel Backup (private preview) and Teams real-time transcripts are reported only by third parties so far; not added.
- Power Platform Studio is mentioned only in third-party posts; not added.
- The two earlier scheduled runs left no trace in the repository (no commits, and the only recorded workflow run succeeded), so they failed before pushing anything. The exact error is not visible from here.

## 18 November 2026, 13:30 GMT: run 1, first build

Added
- Created the repository with README, taxonomy, ontology, metadata schema, spreadsheet, CSV, JSON, LLM.TXT, search terms and Parallel research outputs.
- Captured 120 announcements: 112 from Ignite 2026 and 8 adjacent licensing, partner and pre-Ignite items.
- Sources read: Ignite 2026 live news blog, the Book of News, and the official Microsoft, Azure, Windows, Dynamics 365, Microsoft AI, Tech Community, GitHub changelog and Partner Center pages they lead to.

Parallel runs
- 3 test runs (Copilot and agents; Azure, data and GitHub; security, Microsoft 365, Windows and business apps) and 1 deep research run on gaps, licensing and industry. Outputs saved in research/parallel/2026-11-18/.
- Deep research at high effort timed out twice at the connector; completed at medium effort.

Format changes made after reviewing the Parallel runs
- Added `status_category` (normalised) alongside `status` (Microsoft's wording), with a Mixed value for announcements whose parts sit at different stages.
- Added `ignite_scope` to separate stage announcements from adjacent November partner and licensing news.
- Added `licensing` because several items carry licence prerequisites.
- Added `secondary_source` and `verification` so each row shows what kind of page it rests on.
- Replaced one third-party citation with the official Office blog.
- LLM.TXT lines now start with the status in square brackets, grouped by product family, and end with the source URL and id.
- Spreadsheet gained Summary and Sources tabs.

Known gaps
- No official Ignite announcements found yet for Power Apps, Power Automate or Security Copilot; Teams Ignite post and most industry news still to read.
