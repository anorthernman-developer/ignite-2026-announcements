# Search terms for Parallel Monitor and deep research

Compiled 18 November 2026 from the live news blog, the Book of News and four Parallel runs. Update this list on each run when new product names appear.

## 1. Ready-to-paste Monitor query

Parallel Monitor watches the web on a schedule and alerts on new matches. The connected Parallel tools here have no Monitor function, so paste this into Parallel Monitor yourself.

Query:

```
New or updated Microsoft product and service announcements from Microsoft Ignite 2026 (17-20 November 2026), published on news.microsoft.com (Ignite live news and Book of News), blogs.microsoft.com, azure.microsoft.com/blog, techcommunity.microsoft.com, microsoft.ai/news, blogs.windows.com, github.blog/changelog or learn.microsoft.com. Report each announcement with product, what changed, release status (GA, public preview, private preview, Frontier, coming soon, retirement, pricing), availability date or regions, and the source URL. Include status changes to items already announced at Ignite 2026, such as preview moving to GA. Ignore third-party commentary and pre-November 2026 news.
```

Suggested cadence: every 8 hours during Ignite week (to match the 3 runs a day), then daily until 31 December 2026 to catch December GA dates.

Second Monitor (licensing and partner changes):

```
Microsoft licensing, pricing, Copilot Credits, Microsoft 365 E5/E7, Copilot Business, CSP and Microsoft AI Cloud Partner Program changes announced from 17 November 2026, from learn.microsoft.com/partner-center/announcements, microsoft.com/licensing/news or official Microsoft blogs. Report the change, effective date, who it affects and the source URL.
```

## 2. Ready-to-paste deep research prompt (run once, high effort)

```
Build a complete, de-duplicated catalogue of product and service announcements made at Microsoft Ignite 2026 (17-20 November 2026). Use the Book of News (https://news.microsoft.com/events/ignite/2026/book-of-news/) and the live news blog (https://news.microsoft.com/events/ignite/2026/live-news/) as primary sources, then official Microsoft blogs. For each announcement give: product family, product, capability, short description, status (GA, public preview, private preview, Frontier, coming soon, retirement, pricing), availability date and regions, audience, licensing prerequisites, and official source URL. Pay extra attention to Power Platform, Teams, SharePoint, Purview, Intune, Edge for Business, Security Copilot, licensing and industry solutions. Flag anything not verified on an official Microsoft page.
Exclude items already listed in https://github.com/anorthernman-developer/ignite-2026-announcements/blob/main/LLM.TXT and report only announcements or status changes not in that file.
```

Runs 5 to 7 worked better when the last line was replaced with an explicit list of the source URLs already cited in scripts/data.py, plus a request for status changes since the previous run and for post-event "What's new" roundups; run 7 also asked for monthly product roundups and GCC or GCC High rollouts. See research/parallel/2027-01-01/prompt.txt for the latest version (1 January 2027; the URL list is regenerated from scripts/data.py with the same shortening each run) and research/parallel/2026-12-15/prompt.txt for 15 December 2026, which lists the cited URLs in a shortened form (https://, www. and /en-us/ dropped, techcommunity slugs cut to the board and numeric post id) so the prompt stays under the 15,000-character limit; research/parallel/2026-12-14/prompt.txt for 14 December 2026 (and research/parallel/2026-12-08/prompt.txt for 8 December), which also asks for December GA of Ignite previews, Learn "What's new" pages, roadmap or Message center posts, and Ignite follow-up posts for the areas still marked as gaps.

Run it as an asynchronous task so high effort does not time out: `parallel-cli research run -f prompt.txt --processor pro --text --no-wait --json`, then `parallel-cli research poll <run_id> --timeout 1200 -o deep-research-pro`.

## 3. Keyword search terms by category

Use these as Parallel web_search queries (3 to 6 words each) or as Monitor keywords.

### Event and indexes
- Microsoft Ignite 2026 Book of News
- Ignite 2026 live news announcements
- Ignite 2026 what's new site:techcommunity.microsoft.com
- Ignite 2026 site:azure.microsoft.com/en-us/blog
- github.blog changelog Ignite releases 2026

### Microsoft Copilot
- Copilot app Home Office in Copilot GA
- Copilot Cowork Ignite 2026 what's new
- Copilot Today Brief Today Feed
- Copilot Workspaces Frontier
- Autopilot Frontier rollout Entra Agent ID
- Copilot Code general availability December
- Copilot Managed Runtime generally available
- Copilot Plugin Catalog aka.ms/plugins

### Agents and governance
- Agent 365 Cost Management FinOps for AI
- Agent 365 Business Analytics Frontier
- Agent 365 Tools Registry MCP
- Dynamic Agent Risk preview
- Copilot Studio Agent Accounts public preview
- Windows 365 for Agents Copilot Credits

### Microsoft IQ
- Microsoft IQ enterprise context management
- Work IQ Retrieve API A2A MCP
- Foundry IQ knowledge graphs Retriever 1
- Fabric IQ ChatGPT Claude connectors
- Web IQ generally available

### Models and Foundry
- MAI Code 2 Flash Foundry
- MAI Cyber 2 Flash MDASH
- MAI Image 2.7 pricing
- MAI Realtime 1 speech-to-speech
- Microsoft-Decision-1.1 Foundry
- MAI Licensed Weights Frontier Company
- Maia 300 accelerator 2027
- Foundry Agent Optimizer Programmed Training

### Azure and infrastructure
- Azure Cobalt 200 VMs regions
- Azure Catalyst agentic modernization
- Azure SRE Agent enterprise controls
- Agent Grid Agent Sandbox AKS
- Windows Server 2028 preview
- Azure Local disconnected operations sovereign
- Sovereign Control Panel public preview
- Azure Arc Google Cloud connector GA
- Arc Kubernetes onboarding GKE EKS
- Hotpatch Azure Arc free Windows Server 2025
- Azure Policy enrollments IP filtering
- Azure Service Groups generally available
- Resiliency Manager regional resiliency preview
- Azure Catalyst MongoDB container assessment
- Azure Catalyst VMware Hyper-V Azure Local

### Data
- Azure HorizonDB generally available
- Fabric HorizonDB PostgreSQL preview
- Rayfin Fabric apps GA
- Database Hub Fabric database agents
- Power BI custom data apps preview
- Azure SQL Database container preview
- Cosmos DB managed MCP server
- SSMS GitHub Copilot BYOM Foundry Local
- MSSQL VS Code Query Performance Dashboard
- Data API builder CLI redeploy
- SqlPackage 170.6 Ignite
- Azure SQL Managed Instance Next-gen GP zone-redundant
- SQL Server 2025 Ubuntu 26.04 Delos Cloud

### Developer and GitHub
- Microsoft Copilot SDK 2.0
- GitHub Copilot Evals public preview
- GitHub Copilot app Azure DevOps
- GitHub Copilot code review Ignite

### Security
- Microsoft Perception generally available
- AI Transparency Initiative Microsoft
- Integrated Security Operations Center Defender
- Defender vulnerability shielding
- Entra Agent ID local agents
- Purview grounding protection Copilot
- Baseline Security Mode 2026
- Azure Firewall Premium AI add-on
- Azure Firewall prompt injection Purview DLP
- Codename MDASH preview

### Windows and endpoints
- Windows endpoint security platform GA
- Microsoft Execution Containers MXC
- Windows 365 Direct Stream GPU
- Intune Ignite 2026 what's new

### Business applications and partners
- Dynamics 365 in Copilot plugins
- Dynamics 365 Activate SAP ECC
- Copilotforce Salesforce Microsoft
- Contact Center Intelligence Genesys Five9

### Licensing, partner programme and retirements
- Partner Center announcements November 2026
- Copilot Business usage-based billing CSP
- Microsoft 365 Copilot without base licence
- Purview Data Governance retirement
- Microsoft 365 E7 pricing

### Gaps to chase
- Power Apps Ignite 2026 announcements
- Power Automate Ignite 2026 announcements
- Security Copilot Ignite 2026
- What's new Microsoft Teams Ignite 2026
- Ignite 2026 healthcare retail manufacturing public sector

### Added 23 November 2026
- Teams Agentic Users public preview
- Teams agent HTML widgets socket mode Teams SDK
- Viva Engage Community Agent Ignite 2026
- Viva Engage communication plans private preview
- Copilot in canvas apps generally available
- Business applications in Work IQ Power Apps
- Power Platform Ignite 2026 hybrid authoring MCP servers
- Power Automate desktop Flowchart view Flow Map
- Teams Channel Backup private preview
- Teams real-time transcripts Work IQ
- Security Analyst Agent Security Copilot Ignite

### Added 24 November 2026 (run 4)
- SharePoint content governance Ignite 2026
- Microsoft 365 Backup Teams Channel Backup
- Entra Backup and Recovery Premium
- Agent rewind Microsoft 365
- Frontier Tuning private preview
- Business Applications in Work IQ generally available
- Dynamics 365 ERP in Work IQ
- Foundry Toolboxes skills Shell tool
- Voice agents Foundry Agent Service GA
- Azure Managed Redis Ignite 2026

### Added 30 November 2026 (run 5)
- What's new Azure Monitor Ignite 2026
- What's new Microsoft Foundry Ignite 2026 devblogs
- AKS Microsoft Ignite 2026 managed GPU node pools
- Azure Container Apps Ignite 2026 Sandboxes Express
- Windows 365 at Ignite 2026 Cloud PC
- Purview classification refresh auto-labelling Ignite 2026
- Fabric Data Warehouse at Ignite 2026

### Added 1 December 2026 (run 6)
- What's New in Microsoft Copilot November 2026 (monthly roundup on techcommunity; gives rollout dates for Ignite features)
- Copilot Cowork GCC generally available
- GitHub changelog Agent 365 Copilot activity
- What's new Azure DocumentDB Ignite 2026
- What's new with Microsoft Perception at Ignite 2026
- Foundry hosted agents egress controls GA
- Teams intelligent call delegation consecutive interpretation
- site:techcommunity.microsoft.com/blog/publicsectorblog Ignite 2026

### Added 2 December 2026 (run 7)
- Azure Compute Ignite 2026 infrastructure (techcommunity azurecompute; one executive post links to many single-feature posts)
- VM adaptive placement compute templates
- Azure confidential computing Ignite 2026 what's new
- Azure Infrastructure Resiliency Manager GA
- GitHub Copilot JetBrains Ignite releases
- Copilot Studio Ignite 2026 business processes
- Logic Apps Automation Ignite 2026
- Defender threat intelligence zero-day Ignite 2026
- AI Business Solutions partners Ignite recap

### Added 7 December 2026 (run 8)
- What's new in Microsoft Entra December 2026 (monthly roundup; organised around the Ignite Entra session, gives GA and preview labels)
- What's new in Microsoft Security December 2026 (In the Loop series on the Security blog)
- Azure on your terms Ignite 2026 (Azure blog recap of 2 Dec: IoT, Azure Local, sovereign)
- Azure Arc portal updates Ignite 2026
- Azure SRE Agent Ignite 2026 Grafana
- Fabric November 2026 feature summary
- Microsoft Marketplace Ignite 2026 private offers
- MCP firewall Global Secure Access
- Conditional Access policy plans

### Added 8 December 2026 (run 9)
- Azure Database for PostgreSQL Ignite 2026 (adforpostgresql blog; product-team post with GA and preview labels)
- Azure Mv4 Mbv4 CXL Ignite 2026 (sapapplications blog)
- Microsoft and SAP at Ignite 2026 (SAP on Azure roundup: Sentinel for SAP, ISOC pricing, Azure Backup, ABAP)
- Azure Workload Center for SAP limited preview
- Machine Configuration Ignite 2026 baseline remediation (azuregovernanceandmanagementblog)
- Azure Resource Manager MCP server Ignite 2026
- App Service Ignite 2026 updates geo-redundancy (appsonazureblog)
- People and org context Work IQ (microsoft-copilot-blog)
- Hosted agents on your own AKS public preview (Foundry devblog)
- Copilot Code preview Windows Insiders

### Added 14 December 2026 (run 10)
- Secure and govern Microsoft Copilot and Cowork Ignite 2026 updates (microsoft-copilot-blog, 8 Dec; follow-up with GA and 2027 dates)
- Copilot compliant web search
- What's new in Copilot Studio December 2026 (monthly update on the Copilot Studio blog)
- Microsoft Copilot Connectors Update November 2026 (monthly series, published early the following month)
- Mission Forward Copilot for Government (publicsectorblog; GCC, GCC High and DoD availability)
- Sentinel connector builder agent generally available
- Azure Elastic SAN Next Generation (azurestorageblog, msignite tag)
- Power BI at Ignite semantic views (Power BI Updates Blog)
- GitHub Copilot Fusion updates
- MC1587361 Copilot Code (Message center; check for a public official page)

### Added 15 December 2026 (run 11)
- Azure Storage innovations Ignite 2026 (Azure Blog, 9 Dec; storage roundup)
- Azure Blob Storage Turbo tier
- Blob over RDMA GPU Direct Storage
- Distributed Accelerator for Cloud Storage
- Azure Managed Lustre 120 PiB online expansion
- Azure Files Scale Performance
- Azure NetApp Files large-volume breakthrough mode
- Azure Disks instant access VM restore points
- NAS assessment Azure Catalyst
- Plugin for Microsoft Foundry GitHub Copilot app generally available (check for an Ignite link)
- What's new in Copilot Cowork (Learn, monthly)

### Added 16 December 2026 (run 12)
- What's new in Azure Boost Ignite 2026 (techcommunity azurecompute, 15 Dec)
- Guest RDMA public preview Azure Boost
- Dnsv6 network-optimized VMs connections per second
- What's new Azure Document Intelligence Content Understanding Ignite 2026 (Foundry devblog, 11 Dec)
- Azure Linux 4 generally available
- Azure Databricks Ignite 2026 Genie Copilot
- GitHub Copilot code review generally available December 2026
- Partner Blog what Microsoft Ignite 2026 means for you (partnernews board; recaps that name Ignite GA items)

### Added 17 December 2026 (run 13)
- Microsoft Perception MCP server generally available (perception-blog, 15 Dec)
- Agent 365 connected platforms Entra Agent ID third-party agents (agent-365-blog, 16 Dec)
- What's new in Microsoft Intune December 2026 software compliance policy
- Windows security at Ignite 2026 (Windows Experience Blog, 17 Nov)
- post-quantum TLS Windows ML-KEM ML-DSA
- Windows Hello passwordless web sign-in hybrid joined Ignite 2026
- IAKerb remote lock BitLocker TPM PIN Pluton Key Storage Provider

### Added 22 December 2026 (run 15)
- What's new in Azure Logic Apps at Microsoft Ignite 2026 (integrationsonazureblog, 17 Nov)
- HL7 connector GA MLLP connector Logic Apps healthcare
- MSMQ connector Logic Apps public preview
- Observability for Fabric Apps coding agent Application Insights
- Foundry Browser Automation bring your own proxy CAPTCHA Web Bot Auth

### Added 31 December 2026 (run 21)
- Azure API Management Unified Model API
- Azure API Management Applications feature public preview

### Added 1 January 2027 (run 22)

- Posture Prioritization Agent Microsoft Perception
- Plan for posture remediation playbook
- On-Premises Baseline Security Mode Exchange Server SharePoint Server
- Azure Monitor Tracing Platform Trace Analytics public preview
- Azure HorizonDB Private Link Entra authentication customer-managed keys
- What's new in Azure database security Ignite 2026

## 4. Objectives (for Parallel objective fields)

- List every product and service announcement in the official Ignite 2026 post for <product>, including posts already cited, so each capability can be compared with the catalogue.
- Find official Microsoft announcements from Ignite 2026 for <product>, with release status, availability date and source URL.
- Find any status change since 18 November 2026 for <announcement title>, for example preview to GA.
- Find licence prerequisites and pricing for <announcement title> on an official Microsoft page.

### Added 23 November 2026 (run 3)
- What's new Ignite 2026 site:devblogs.microsoft.com
- Azure API Management Ignite 2026 AI Gateway
- Azure Functions Durable Task Scheduler Ignite 2026
- Foundry Agent Service Ignite 2026 browser automation
- Microsoft Sentinel Ignite 2026 what's new
- Intune Vulnerability Remediation Agent
- Edge for Business writing assistance Journeys
- SharePoint Work IQ context enhancements

## 5. Notes from runs

23 November 2026 (run 3)
- The monitor query worked well as a web_search objective. Product-level "What's new at Ignite 2026" posts on techcommunity.microsoft.com and devblogs.microsoft.com gave most new rows, so the Azure services terms above were added.
- The Parallel web_search API accepts 5 search_queries per call; a sixth is dropped. Split longer lists across calls.
- The deep research prompt at high effort timed out at the Parallel MCP connector again (18 and 23 November). Medium completes in about a minute. Use the Parallel web app or asynchronous Task API for high effort.
- At medium effort the deep research mostly repeats Book of News items already in the data. Next time, add this line to the prompt to focus it: "Exclude items already listed in https://github.com/anorthernman-developer/ignite-2026-announcements/blob/main/LLM.TXT and report only announcements or status changes not in that file."

24 November 2026 (run 4)
- Deep research at high effort worked when run through parallel-cli as an asynchronous task (`--processor pro --no-wait`, then a bounded poll). It finished in about 6 minutes. The MCP connector timeouts on 18 and 23 November were the synchronous call, not the processor.
- The LLM.TXT exclusion line did not work well: the run said it could not complete the comparison with a 144-line file, and its candidates were all already in the data. It did help spot two items missing from summaries. Next time try asking it to list only items from product-level "What's new at Ignite 2026" posts on techcommunity.microsoft.com and devblogs.microsoft.com, rather than the Book of News.
- The monitor sweep worked best with `--mode advanced`, `--after-date 2026-11-17` and 5 keyword queries alongside the monitor objective. It gave all 15 new rows. Single product posts such as the SharePoint content governance post can hold 10 or more announcements, so fetch them in full (`parallel-cli extract --full-content --full-content-max-chars 60000`); the default 15,000 characters cut the page off.

30 November 2026 (run 5)
- Deep research at pro through parallel-cli (asynchronous, bounded poll) completed in 5 minutes 16 seconds. Replacing the LLM.TXT exclusion line with an explicit list of the source URLs already cited in scripts/data.py (64 pages), and asking for product-level "What's new" posts rather than the Book of News, worked much better: it found 6 official posts not cited before, which gave 24 of the 30 new rows. Keep doing this: build the exclusion list with `grep -oE '"https?://[^"]+"' scripts/data.py | sort -u`.
- Product-team roundups published after the event (for example the Foundry "What's new | Ignite 2026" post on 24 November) still appear. Search devblogs.microsoft.com and techcommunity.microsoft.com for "What's new ... Ignite 2026" each run.
- When passing the monitor query to `parallel-cli search` from a script, extract the query line itself, not the code fence around it; an empty objective still runs the keyword queries but loses the monitor framing.
- Security Copilot, Teams end-user features, Power Automate, Power Pages and Copilot Studio still return no official Ignite posts.

1 December 2026 (run 6)
- Deep research at pro completed in 6 minutes 46 seconds with the cited-URL exclusion list (71 pages, built with the grep command above). It reported few new items, which suggests the product-level Ignite posts are now mostly covered; its most useful lead was the monthly "What's New in Microsoft Copilot" roundup, which gives rollout dates and status for Ignite features. Add a line asking for monthly product roundups and GCC or GCC High rollouts on each run.
- The monitor sweep returned only pages already cited. Its value now is as a check for status changes; consider narrowing `--after-date` to the previous run date so older pages drop out.
- GitHub changelog "Related posts" lists on a fetched changelog page are a quick way to find other Ignite-week changelog entries.
- Some news.microsoft.com/source URLs redirect to blogs already cited; fetch before treating them as new.

2 December 2026 (run 7)
- Deep research at ultra (instead of pro) through parallel-cli completed in about 20 minutes, against 5 to 7 minutes for pro. Poll with `--timeout 1500` or run two bounded polls; a 600-second poll times out locally while the task keeps running. Ultra found 5 official posts that the pro run on 1 December had not reported (Copilot Studio, JetBrains, Logic Apps Automation, Defender threat intelligence, the AI Business Solutions partner recap), so it was worth the extra time while the product-level posts are mostly covered.
- Narrowing the monitor sweep to `--after-date 2026-11-30` still returned Ignite-week pages, because the index returned no publish dates. It did surface the Azure Compute Ignite post (updated 30 Nov), which gave 10 rows. Keep the narrowed date and swap in fresh keyword queries each run.
- Executive "Ignite 2026" posts on product-group blogs (for example techcommunity azurecompute) link to many single-feature posts. Fetch the executive post in full, then fetch the linked posts with an objective about release status; several links are Outlook safelinks, so take the techcommunity URL from inside the safelink before fetching.
- The deep research flagged secondary-only December dates (Copilot Studio Python code node, document generation, Dataverse agent users, Power Pages MCP server, GCC High roadmap items). Check these against official pages on the next run.

7 December 2026 (run 8)
- Deep research at ultra through parallel-cli completed in about 15 minutes; one poll with `--timeout 1500` was enough. With 87 cited pages excluded it found 3 official posts with Ignite links (Fabric November feature summary, Marketplace Ignite post, Azure recap of 2 Dec), but it is now conservative: it declines to count monthly roundups as Ignite items unless the page links them to Ignite. Keep it for coverage checks, not as the main source of rows.
- A second Parallel web search aimed at December status changes (`--after-date` set to the day before the previous run, keyword queries such as "now generally available December 2026 Microsoft" and "What's new Microsoft Intune December 2026") worked better than the monitor query: it returned dated pages (1 to 4 December) and gave 4 of the 7 new sources. The monitor query still returns mostly undated Ignite-week pages. Run both each time.
- Monthly roundups published in early December (Entra, Security "In the Loop", Windows 365) are the best place to confirm status. Where a roundup item matches an Ignite post already cited (for example the Entra Ignite post), cite the Ignite post as source and the roundup as secondary_source; use an Adjacent scope only when the roundup gives no Ignite link.
- Results can carry WAF token query strings (`?afd_azwaf_tok=...`) on techcommunity URLs. Strip them before saving or comparing URLs.

8 December 2026 (run 9)
- Deep research at ultra through parallel-cli (blocking run with `--timeout 3000`) completed in about 15 minutes. The exclusion list was built from every source_url and secondary_source in scripts/data.py (94 pages). Adding a line naming the gap areas led it to product-group blogs not covered before (Azure governance, PostgreSQL, SAP on Azure, App Service), which gave 7 of the 10 rows. Asking for "product-team blogs on product-group boards" (azuregovernanceandmanagementblog, adforpostgresql, sapapplications, appsonazureblog) is worth keeping.
- The status sweep again beat the monitor query for dated items: with `--after-date 2026-12-04` it returned the Foundry bring-your-own AKS public preview (7 Dec) and the Copilot Code Windows Insider preview (4 Dec). The monitor query still returns mostly undated Ignite-week pages.
- Status-change posts (preview arrives, GA arrives) for items announced as "coming soon" at Ignite are now the main source of new rows. Keep a watch list of rows with "coming soon", "early December" or "GA December 2026" in availability and search for each by name.

14 December 2026 (run 10)
- Deep research at ultra through parallel-cli (`--no-wait --json`, then `research poll <run_id> --timeout 3000 -o deep-research-ultra`) completed in about 13 minutes. Note that `research poll` has no `--text` flag; the text schema is set at creation. With 104 cited pages the prompt reached 15,103 characters and the CLI truncates at 15,000, cutting the last URLs. Next run, shorten the URL list (for example drop the techcommunity URL slugs and keep only the board and numeric post id, or drop pages with no remaining leads) or move the instructions after the list so truncation only removes URLs.
- Naming a specific December GA (Copilot Code) in the prompt made the run look for it, but it correctly rated the only public evidence, a third-party Message center mirror, as unverified. For Message center items, check the Microsoft 365 roadmap through the Microsoft Release Communications connector (get_m365_roadmap_by_id) and the Learn page, and treat the mirror as a lead only.
- With `--after-date 2026-12-08` both sweeps returned dated December pages for the first time in several runs: the monitor query gave 4 official posts not cited before and the status sweep gave the Sentinel GA. Monthly product updates published in the second week of December (Copilot Studio, Copilot connectors) carry status changes for Ignite items; search for "What's new in Copilot Studio" and "Copilot Connectors Update" each month.
- Ignite session follow-up posts on industry boards (publicsectorblog) gave the government cloud row; search "<industry> blog Ignite 2026 session" for the remaining industry gaps.

15 December 2026 (run 11)
- Shortening the exclusion list (drop https://, www. and /en-us/, cut techcommunity slugs to the board and numeric post id) brought 114 URLs into an 11,943-character prompt with no truncation. Keep this format.
- Deep research at pro finished in 3 minutes but returned only posts that overlap existing rows. With the catalogue at 251 rows, the sweeps now matter more than the deep research run.
- The status sweep returned mostly third-party pages, but one (a write-up of Azure Storage Ignite updates) led to an official Azure Blog roundup published on 9 Dec that no earlier run had found. Treat dated third-party write-ups as leads, open the official post they cite, and search product-area roundups on azure.microsoft.com/blog by name (storage, networking, compute, databases) for the weeks after Ignite.

16 December 2026 (run 12)
- Deep research at pro finished in about 2 minutes with 115 cited pages excluded (12,264 characters). It found one Ignite-day post not cited before (Azure Databricks), so it still finds occasional gaps from the event itself; keep it.
- A third sweep limited to official domains (`--include-domains microsoft.com,github.blog,microsoft.ai,fabric.microsoft.com`, `--after-date` about a week back) cut out third-party recaps and gave two official follow-up posts in one pass. Run it each time alongside the monitor and status sweeps.
- Product-group "What's new in <product> - Ignite 2026" posts are still appearing four weeks after the event (Azure Boost on 15 Dec). Partner Blog recaps on the partnernews board name Ignite GA items and are a good way to spot day-one posts missed earlier (Azure Linux 4).
- The Microsoft 365 roadmap check through the Microsoft Release Communications connector caught the Copilot Code move to Rolling out before any blog post. Check roadmap items for every row marked "GA December 2026" on each run.
- When pulling the monitor query out of this file in a script, use `grep -m1 '^New or updated Microsoft product'`; a line-offset sed after "Query:" picked up the code fence instead.

17 December 2026 (run 13)
- Deep research at pro finished in about 2 minutes with 122 cited pages excluded (12,824 characters). Its one useful lead was a product-area Ignite post (Windows security) whose own aka.ms links pointed to detailed follow-up posts not cited before. When a new Ignite post turns up, resolve its aka.ms "learn more" links (`curl -sI <aka.ms link>` shows the target) and read each linked post; that gave 2 of the 6 rows.
- The domain-limited follow-up sweep again gave the most official posts (Perception MCP server GA, Agent 365 connected platforms). Keep it each run. Monthly "What's new in Microsoft Intune" posts flag items "announced at Microsoft Ignite" that move to preview or GA; search for the month's post by name.
- The status sweep after 16 December returned mostly GitHub changelog items with no Ignite link and third-party mirrors; it found nothing new this time. Consider narrowing it with `--include-domains` as well.
- Run each `parallel-cli` command with its own `-o` path inside the run folder; when several commands are chained with `&` after a single `cd`, only the first runs in that folder.

21 December 2026 (run 14)
- Deep research at pro via parallel-cli finished in about 2 minutes 16 seconds with 128 cited pages excluded (12,880 characters); calling Parallel MCP `web_research` synchronously at high effort timed out, confirming that async `parallel-cli research run --no-wait` + `poll` is still required for pro runs.
- The dated domain-limited follow-up sweep (`--after-date 2026-12-15`) again produced the highest-yield official leads, surfacing both the Azure Networking Hollow Core Fiber post (explicitly tied to an Ignite 2026 announcement) and the Microsoft Learn `What's new in Copilot Cowork` page.
- Microsoft Learn product what's-new pages (`learn.microsoft.com/en-us/copilot/cowork/whats-new`, `learn.microsoft.com/en-us/intune/whats-new`, `learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new`) catch December GA transitions (such as Accounting in Cowork GA and GPT 6.2 Sol in GCC) that do not always get a dedicated blog post; include them in the follow-up sweep.
- Added terms: Hollow Core Fiber East US, Entra PIM Azure Arc VM My Access, redesigned PIM policies, Accounting in Cowork GA, Cowork local browser actions Edge.

22 December 2026 (run 15)
- The run 14 prompt saved in research/parallel/2026-12-21/prompt.txt was cut off mid-sentence ("...published after Ignite (networking, ") where the exclusion header begins, although the changelog said no truncation. Check that the prompt text before the exclusion list ends with a complete sentence before each run. Run 15 restored the closing paragraph from the run 13 prompt.
- Deep research at pro via parallel-cli (`research run --no-wait`, then `poll`) finished in about 2 minutes with 131 cited pages excluded (13,396 characters). It found two Ignite-day posts not cited before (the Logic Apps Ignite roundup and the Foundry Browser Automation Ignite post), so pro deep research is still worth running for older gaps, not only for new posts.
- The monitor query returned mostly cited Ignite-week pages but also the Fabric Apps observability post from 17 November, which earlier runs had not reviewed. Compare every monitor result, including undated or Ignite-week pages, against scripts/data.py rather than only looking at recent dates.
- Dated sweeps after 18 and 19 December returned mostly index, tag and Learn what's-new pages. Learn what's-new pages (Windows 365, Azure Virtual Desktop, Fabric, Copilot Cowork) showed December releases but none tied to Ignite 2026 this time.
- Added terms: Logic Apps HL7 MLLP MSMQ, Fabric Apps observability coding agent, Foundry Browser Automation proxy CAPTCHA.

23 December 2026 (run 16)
- Synchronous Parallel MCP `web_research` at high effort timed out again (MCP -32001), confirming that async `parallel-cli research run --no-wait` + `poll` remains necessary for pro runs. The pro run (`trun_249f1a154b1848179ef9d0863273523c`) finished in 1 minute 30 seconds with 133 cited pages excluded (13,531 characters).
- Year-in-review posts on `devblogs.microsoft.com` (such as the Microsoft SQL Year in Review of 10 December 2026) are high-yield leads because they link back to uncited Ignite 2026 product-team roundups and record post-Ignite GA dates (such as SqlPackage 170.6 GA on 24 November 2026).
- Four Parallel MCP `web_search` sweeps ran cleanly alongside the async deep research and checked the monitor query, dated status changes, gap areas and Copilot Code GA.
- Added terms: SSMS GitHub Copilot BYOM Foundry Local, MSSQL VS Code Query Performance Dashboard, Data API builder CLI redeploy, SqlPackage 170.6 Ignite, Azure SQL Managed Instance Next-gen GP zone-redundant, SQL Server 2025 Ubuntu 26.04 Delos Cloud.

24 December 2026 (run 17)
- Deep research at pro via `parallel-cli` (`trun_249f1a154b1848179470ce6cecfe2cce`) ran directly via `research run --no-wait` + `poll` without wasting time on the synchronous MCP timeout, finishing in about 1 minute 30 seconds with 137 cited pages excluded (13,820 characters).
- Even when pro deep research flags that it cannot exhaustively verify every item against a long exclusion list, its candidate leads still uncover uncited official Ignite-week posts — here, the 16 November Azure Infrastructure Blog post on Kubernetes Center (`4569688`), which added two new entries (unified multicluster/monitoring/Fleet management and AI Manager on AKS preview).
- Four Parallel MCP `web_search` sweeps ran cleanly in parallel alongside the async deep research, checking the monitor query, dated status changes (20 to 24 December), gap areas and Copilot Code GA and licensing.
- Added terms: Kubernetes Center multicluster update insights, Kubernetes Center Fleet Resource Placement, AI Manager on AKS preview.

28 December 2026 (run 18)
- Deep research at pro via `parallel-cli` (`trun_249f1a154b1848178360e81a651f949b`) finished in about 1 minute 30 seconds with 138 cited pages excluded (13,885 characters). It found one uncited Ignite-day post, Premium SSD v2 for Azure Database for MySQL (public preview), so product-team database blogs outside SQL and PostgreSQL are still worth checking.
- The year-in-review sweep (after 10 December 2026) found the Azure Cosmos DB Year in Review (12 December 2026). Comparing its Ignite items with the already cited Cosmos DB Ignite post showed four Ignite announcements that the existing bundled Cosmos DB row did not record. When a year-in-review or roundup links an Ignite post that is already cited, check each item it lists against the rows that cite that post, not just against the URL list.
- Five `parallel-cli search` sweeps ran alongside the deep research: the monitor query, a dated domain-limited follow-up, gap areas, year-in-review posts and Copilot Code GA and licensing.
- Added terms: Azure Database for MySQL Premium SSD v2, Cosmos DB semantic reranker BM25 score projection, Microsoft Embedding 1 Cosmos DB, Cosmos DB throughput buckets GA, Azure RBAC integration Cosmos DB, Azure Cosmos DB year in review 2026.

29 December 2026 (run 19)
- Deep research at pro via `parallel-cli` (`trun_249f1a154b184817bfb651a643b1ed7f`) finished in about 2 minutes with 143 cited pages excluded (14,310 characters). It found three uncited official Ignite posts on techcommunity boards not searched by name before: azurearcblog (Azure Arc Ignite roundup, 4573259), azuregovernanceandmanagementblog (governance roundup, 4571751) and reliability-and-resiliency-in-azure (regional resiliency, 4573795). Add these boards to the product-group board list in the prompt.
- When a board already has one cited Ignite post (such as the Azure Arc portal updates post), check the board for a second Ignite roundup; the Arc roundup covered different items from the cited portal post.
- Leads tied to Ignite only by a third-party index (Aspire 17, Planner unified plans) did not mention Ignite on the official page, so they were not added.
- Added terms: Azure Arc Google Cloud connector GA, Arc Kubernetes onboarding GKE EKS, Essential Machine Management Day N, Arc TPM-backed identity, Hotpatch Azure Arc free Windows Server 2025, Fleet Manager Flux GitOps, Azure Policy enrollments IP filtering, Azure Service Groups GA, regional resiliency Resiliency Manager gated preview.

30 December 2026 (run 20)
- Grouping Tech Community exclusions by board (one line per board, followed by its post ids) reduced today's 146-page prompt from 14,968 to 13,036 characters without dropping any page. Use this format for future runs; see research/parallel/2026-12-30/prompt.txt.
- Deep research at pro (`trun_249f1a154b184817b80f09406a19eb39`) and the monitor query returned only duplicates or items without a confirmed Ignite link. The targeted gap sweep, with separate queries for Azure Backup, Azure networking, Visual Studio and Power Automate, found the Azure Firewall Premium post (4573399) and the Azure Migration and Modernization Blog post on Azure Catalyst (4573988), which gave 5 new announcements.
- Compare Tech Community URLs without regard to the case of the board name: AzureCompute and azurecompute identify the same board. Previously reviewed but uncited pages include 4573380 (SRE Agent in Container Apps), 4584205 (Copilot for Government), 4574234 (Intune), 4573659 (Azure Backup for Cosmos DB) and 4573791 (Resiliency Manager).
- Next run: continue with separate product queries for uncovered products.
- Added terms: Azure Catalyst MongoDB container assessment, Azure Catalyst VMware Hyper-V Azure Local, Azure Firewall Premium AI add-on, Azure Firewall prompt injection Purview DLP.

31 December 2026 (run 21)
- Lowercasing Tech Community board names when building the exclusion list merged 4 boards that were split by letter case on 30 December 2026. All 148 cited pages fitted into a 13,573-character prompt. Use this method for future runs; see research/parallel/2026-12-31/prompt.txt.
- Deep research at pro (trun_249f1a154b184817999feebfdc31851c) asked for an explicit Ignite link and returned no new eligible announcement. It repeated the Windows 365 November 2026 recap (4558779); that recap does not tie its Liquidware, Nerdio and WorkspaceDNA partner features to Ignite.
- Comparing individual capabilities in monitor excerpts against existing rows found 2 missing Azure API Management announcements in an already cited post (4574194). Changes: updated the latest prompt reference to today's prompt, added 2 API Management search terms and added an objective for checking capabilities on pages already cited.
- Added terms: Azure API Management Unified Model API, Azure API Management Applications feature public preview.


1 January 2027 (run 22)
- Adding `--after-date 2026-11-17` to the monitor sweep and pointing the 3 keyword queries at gap areas (Teams, Power Automate, Exchange, Viva, Security Copilot, industries, year in review) surfaced 1 uncited Microsoft Perception post with 2 missing capabilities.
- Asking deep research to list capabilities quoted from already excluded roundups, and to flag candidates for row-by-row checks rather than count them as new, produced 2 uncited posts (Azure Monitor agent observability and Azure database security) with 2 missing announcements. See research/parallel/2027-01-01/prompt.txt.
