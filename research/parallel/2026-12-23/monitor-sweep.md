# Run 16 Parallel web search sweeps: 23 December 2026

Four Parallel web search sweeps ran via the connected Parallel MCP server (`web_search`): the monitor query, a dated follow-up and December GA status sweep (19 to 23 December 2026), a gap-area sweep, and a Copilot Code GA and licensing sweep. The Microsoft 365 roadmap API was also checked directly for Copilot Code (571887).

## Triage summary
- Deep research (`trun_249f1a154b1848179ef9d0863273523c`) surfaced the official Microsoft SQL team Year in Review (10 December 2026) and its Ignite 2026 companion post (`What's new across Microsoft SQL at Microsoft Ignite 2026`, 16 November 2026), neither of which was cited in `scripts/data.py`. Five genuinely new announcements were added from those two official posts.
- Monitor sweep returned Azure AI Gateway GA (`4572644`) and HorizonDB (`4573498`), both already tracked in `IGN26-AZ-016`, `IGN26-DATA-004` and `IGN26-DATA-008`.
- Status sweep returned a 17 December Microsoft App Assure repost of the 11 November Sentinel connectors announcement (`4565261`, already tracked in `IGN26-SEC-018`) and community or non-Ignite posts.
- Gap sweep surfaced the 21 December Copilot for Government update (`4584205`, covering GPT-6.2 Sol in GCC Cowork which is already tracked in `IGN26-COP-046`, plus Work IQ memory and Teams updates for GCC, GCC High and DoD without Ignite attribution) and the 18 November financial services blog (customer stories and session pointers rather than new product announcements).
- Copilot Code roadmap item `571887` remains `Rolling out` (last modified 16 December 2026); no official Microsoft blog or Learn announcement of Copilot Code GA was published after 22 December 2026.

## 1. Monitor query sweep

- **Microsoft Ignite 2026 | Book of News** (2026-09-30, already cited)
  - URL: https://news.microsoft.com/events/ignite/2026/book-of-news
  - Excerpt: ### Brand, infra & silicon #### Azure Chaos Studio Workspaces, AKS extension now generally available Azure Chaos Studio Workspaces and the Azure Chaos Studio extension for Azure Kubernetes Service (AKS) are now generally available, expandin
- **Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI | Microsoft Azure Blog** (2026-11-17, already cited)
  - URL: https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai
  - Excerpt: PostgreSQL now has two homes at Microsoft: [**Azure HorizonDB**](https://azure.microsoft.com/en-us/products/horizondb) , generally available for mission-critical scale, and the new [**Fabric HorizonDB**](https://aka.ms/Fabric-HorizonDB) , w
- **Azure Cobalt 200 VMs: Faster compute for modern agentic workloads | Microsoft Azure Blog** (2026-11-17, already cited)
  - URL: https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era
  - Excerpt: ## Products * [Azure Compute](https://azure.microsoft.com/en-us/blog/product/azure-compute/) * [Azure Database for PostgreSQL](https://azure.microsoft.com/en-us/blog/product/azure-database-for-postgresql/) * [Virtual Machines](https://azure
- **Microsoft Ignite 2026 | Live News** (2026-09-30, already cited)
  - URL: https://news.microsoft.com/events/ignite/2026/live-news
  - Excerpt: 12. ## Microsoft Perception: Security at every level of the cyber stack The Microsoft cyber stack has three layers: signals, sensors and actuators; context; and agents, harnesses and models. With the latest threats, innovation is required a
- **What's new in Azure Cosmos DB at Microsoft Ignite 2026 - Azure Cosmos DB Blog** (2026-11-17, already cited)
  - URL: https://devblogs.microsoft.com/cosmosdb/whats-new-azure-cosmos-db-ignite-2026
  - Excerpt: With [Relational-to-CosmosDB modernization assistant](https://learn.microsoft.com/azure/cosmos-db/vscode-extension/cosmos-db-migration-assistant) , now in preview, and [Cosmos DB Agent Kit](https://learn.microsoft.com/en-us/azure/cosmos-db/
- **Azure AI Gateway is now generally available: Ship faster, stay in control | Microsoft Community Hub** (2026-11-17, new URL)
  - URL: https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644
  - Excerpt: ## Connect AI apps and agents to models and MCP tools across providers, and govern access, policies, and costs from one fully managed gateway. Today at Microsoft Ignite 2026, we're announcing the general availability of Azure AI Gateway, a 
- **HorizonDB: PostgreSQL for enterprises, developers, 
and agents on Azure and Fabric | Microsoft Community Hub** (2026-11-17, new URL)
  - URL: https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498
  - Excerpt: Icon for Microsoft rank Microsoft Nov 17, 2026 Today at Microsoft Ignite, we’re thrilled to announce the general availability of Azure HorizonDB and the public preview of Microsoft Fabric HorizonDB, expanding what’s possible with PostgreSQL
- **What’s New in Microsoft Intune at Microsoft Ignite** (2026-11-17, already cited)
  - URL: https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003
  - Excerpt: With Intune's new **software compliance policy** , available in public preview, IT can mark Windows devices running specified unsanctioned agents as noncompliant and use Conditional Access to block access to corporate resources. Users can t
- **What's new in Azure Functions and Durable Task Scheduler at Microsoft Ignite 2026** (2026-11-17, already cited)
  - URL: https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-functions-and-durable-task-scheduler-at-microsoft-ignite-2026/4573933
  - Excerpt: ##### At a glance: Microsoft Ignite 2026 announcements |Area |What's new |Status |Learn more | | --- | --- | --- | --- | |[**Managed Connectors**](#community-4573933-trigger-functions-from-saas-events-and-call-enterprise-apis-with-managed-c
- **Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog** (2026-11-18, already cited)
  - URL: https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
  - Excerpt: ## At a glance |What’s new |What it means for you |Status | | --- | --- | --- | |Shared subnet IPs |Run many more sessions from the same subnet; your session quota still applies |Generally available (GA) | |Private CA trust |Call internal s

## 2. Dated follow-up and December GA status sweep

- **What’s New in Fabric Data Agents, Fabric IQ & MCP | Microsoft Fabric Community** (2026-12-21, new URL)
  - URL: https://community.fabric.microsoft.com/blog/community_blog/what%E2%80%99s-new-in-fabric-data-agents-fabric-iq--mcp/5469459
  - Excerpt: ## Blog Post Power BI Community Blog 8 MIN READ # What’s New in Fabric Data Agents, Fabric IQ & MCP [Praful_Potphode's avatar](https://community.fabric.microsoft.com/users/praful_potphode/1261729) [Praful_Potphode](https://community.fabric.
- **Extend agentic security into your workflows with the new Microsoft Perception MCP server | Microsoft Community Hub** (2026-12-15, already cited)
  - URL: https://techcommunity.microsoft.com/blog/perception-blog/-/4582081
  - Excerpt: Announced at Microsoft Ignite, the Microsoft Perception MCP server is now generally available, extending agentic security into existing tools and workflows, including GitHub Copilot CLI, Visual Studio Code, Microsoft Foundry, and other MCP-
- **Microsoft Ignite 2026: New Sentinel Connectors Announcement | Microsoft Community Hub** (2026-12-17, new URL)
  - URL: http://techcommunity.microsoft.com/blog/microsoft-app-assure/microsoft-ignite-2026-new-sentinel-connectors-announcement/4565261
  - Excerpt: These integrations bring signals from Microsoft and third-party technologies together across the security environment, unlocking richer context for investigations and helping power the new [Integrated Security Operations Center (ISOC) in Mi
- **Weekly Azure Roundup: Foundry Models and Migration Deadlines - Tech Hub** (2026-12-21, new URL)
  - URL: https://tech.hub.ms/all/roundups/weekly-azure-roundup-2026-12-21
  - Excerpt: All new Azure VM SKUs ship with Azure Boost, and supported sizes offer guest remote direct memory access (RDMA) in public preview across all regions, allowing transfers to bypass the TCP/IP stack. The largest Esv7 and Edsv7 sizes support up
- **What’s New in Azure Boost — Ignite 2026 | Microsoft Community Hub** (2026-12-15, already cited)
  - URL: https://techcommunity.microsoft.com/blog/azurecompute/what%E2%80%99s-new-in-azure-boost-%E2%80%94-ignite-2026/4582230
  - Excerpt: At Ignite 2026, Microsoft showed how Azure Boost continues to advance. Azure Boost now ships on every new VM series and delivers up to 400 Gbps of networking on generally available VMs. In preview, it brings Guest RDMA to general-purpose VM
- **What's new in Microsoft Entra: December 2026 | Microsoft Community Hub** (2026-12-03, already cited)
  - URL: https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra-december-2026/4556459
  - Excerpt: At Ignite, we announced the Public Preview of the [**_Identity Risk Reduction Agent_**](https://learn.microsoft.com/security/agentic-security/identity-risk-reduction-agent) , a green team agent that brings Microsoft Entra identity expertise
- **What's new in Microsoft Foundry | Ignite 2026 | Microsoft Foundry Blog** (2026-11-24, already cited)
  - URL: https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026
  - Excerpt: ## At a glance * **[Continuous improvement](#the-continuous-improvement-loop) :** Insights and multi-turn evaluation are GA. Human annotation, rubric evaluators, and new Agent Optimizer capabilities are in preview. * **[Agents](#agents-and-
- **What’s new in Microsoft Intune – December | Microsoft Community Hub** (2026-12-15, new URL)
  - URL: https://techcommunity.microsoft.com/t5/microsoft-intune-blog/what-s-new-in-microsoft-intune-december/ba-p/4537398
  - Excerpt: [Software compliance policy for Windows](https://learn.microsoft.com/intune/device-security/compliance/overview) , which we announced at Microsoft Ignite, is now rolling out in public preview. That policy can also mark that same PC noncompl
- **Azure AI Gateway for Foundry Models with AzAPI | Microsoft Community Hub** (2026-12-15, new URL)
  - URL: https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/azure-ai-gateway-for-foundry-models-with-azapi/ba-p/4582442
  - Excerpt: # Azure AI Gateway for Foundry Models with AzAPI At Ignite, Azure AI Gateway was announced as generally available. [Azure AI Gateway](https://ai.gateway.azure.com/docs) provides a way to “connect apps and agents to models and MCP servers wi
- **Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog** (2026-11-18, already cited)
  - URL: https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
  - Excerpt: ## At a glance |What’s new |What it means for you |Status | | --- | --- | --- | |Shared subnet IPs |Run many more sessions from the same subnet; your session quota still applies |Generally available (GA) | |Private CA trust |Call internal s

## 3. Gap-area sweep

- **Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub** (2026-12-21, new URL)
  - URL: http://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
  - Excerpt: **Unified Copilot experience across Microsoft Teams Chats, Channels, Calls, and Meetings** (Now available in GCC, GCC-H, and DoD) Copilot Chat is now available across Teams chats, channels, calls, and meetings, helping users stay informed a
- **Secure and govern Microsoft Copilot and Cowork: Ignite 2026 updates | Microsoft Community Hub** (2026-12-08, already cited)
  - URL: https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/secure-and-govern-microsoft-copilot-and-cowork-ignite-2026-updates/4580096
  - Excerpt: At Ignite 2026, we announced: * Microsoft Agent 365 tool governance for Copilot Cowork * Microsoft Purview enhanced accuracy for built-in sensitive information types (SITs) * Purview Auto-labeling scalability improvements * Purview Data Los
- **Microsoft Ignite 2026 | Book of News** (2026-09-30, already cited)
  - URL: https://news.microsoft.com/events/ignite/2026/book-of-news
  - Excerpt: Viva Insights will remove its Agent 365 license requirement for agent insights while retaining the requirement for at least 50 assigned Copilot licenses. Eligible organizations can review agent, user and session metrics, export data and exp
- **From conversations to intelligence: What's new for Viva Engage at Microsoft Ignite 2026 | Microsoft Community Hub** (2026-11-17, already cited)
  - URL: https://techcommunity.microsoft.com/blog/viva_engage_blog/from-conversations-to-intelligence-whats-new-for-viva-engage-at-microsoft-ignite/4572999
  - Excerpt: **Where we are headed next:** * We’re working toward ways for Work IQ to bring relevant Engage context into Copilot and Cowork experiences. * Community Agent is getting more capable, with new ways to tap into trusted knowledge, support more
- **Mission Forward: Take another look at Copilot for Government | Microsoft Community Hub** (2026-11-19, already cited)
  - URL: https://techcommunity.microsoft.com/blog/publicsectorblog/mission-forward-take-another-look-at-copilot-for-government/4574881
  - Excerpt: ## What's shipped this fall The changes are already happening. Among them, two updates stand out. Updated chat models are now available in supported government cloud environments. The Auto feature helps select an appropriate model for each 
- **Extend agentic security into your workflows with the new Microsoft Perception MCP server | Microsoft Community Hub** (2026-12-15, already cited)
  - URL: https://techcommunity.microsoft.com/blog/perception-blog/-/4582081
  - Excerpt: Announced at Microsoft Ignite, the Microsoft Perception MCP server is now generally available, extending agentic security into existing tools and workflows, including GitHub Copilot CLI, Visual Studio Code, Microsoft Foundry, and other MCP-
- **New Capabilities for Building Digital Teammates in Microsoft Teams - Microsoft 365 Developer Blog** (2026-11-17, already cited)
  - URL: https://devblogs.microsoft.com/microsoft365dev/new-capabilities-for-building-digital-teammates-in-microsoft-teams
  - Excerpt: New Teams capabilities support this through agent identity, conversational context, visible progress and interactive experiences. Together, they help people explore questions, evaluate recommendations and act without leaving Teams. ## **Wha
- **Ignite 2026: What's new in Microsoft Defender & Sentinel | Microsoft Community Hub** (2026-11-17, already cited)
  - URL: https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975
  - Excerpt: ##### **Strengthen protection against phishing and deepfakes in Microsoft Teams** As attackers increasingly use malicious QR codes and AI-generated impersonation, Defender is expanding protection across Microsoft Teams chats and detection f
- **AI in banking, insurance, & capital markets: Trusted AI | The Microsoft Cloud Blog** (2026-11-18, new URL)
  - URL: https://www.microsoft.com/en-us/microsoft-cloud/blog/financial-services/2026/11/18/ai-in-banking-insurance-capital-markets
  - Excerpt: ## At a glance: Six firms, three segments, one pattern |Customer |Segment |Headline outcome | | --- | --- | --- | |BNY |Banking |AI research capability to investigate fund accounting data discrepancies <sup>1</sup> | |ABN AMRO |Banking |Fin
- **What's new in Copilot Cowork at Ignite 2026 | Microsoft Community Hub** (2026-11-17, already cited)
  - URL: https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/whats-new-in-copilot-cowork-at-ignite-2026/4572242
  - Excerpt: New Microsoft-built plugins and skills make * Additional skills in the **[Sales plugin](https://m365.cloud.microsoft/cowork#/extensions/plugins/P_a76d80a1-a266-3211-bf3f-beec913ccb45) :** 19 skills that help sellers create account briefs, p

## 4. Copilot Code GA and licensing sweep

- **December 2026 announcements - Partner Center announcements | Microsoft Learn** (undated, new URL)
  - URL: https://learn.microsoft.com/en-us/partner-center/announcements/2026-december
  - Excerpt: **Microsoft 365 E7 AI Activation offer** - **New: Microsoft 365 E7 AI Activation offer:** This offer is available through March 31, 2027, for eligible CSP customers purchasing at least 300 new Microsoft 365 E7 licenses on a new subscription
- **Copilot Code: Build Apps from Your Work | Microsoft Copilot** (undated, new URL)
  - URL: https://www.microsoft.com/en-us/copilot/features/code
  - Excerpt: ## Find the right Microsoft Copilot plan for your organization Available with eligible Microsoft 365 Copilot licenses. Usage is billed in Copilot Credits, with spending policies your organization controls. Illustration of two dashboard pane
- **Copilot at Microsoft Ignite: Expanding what’s possible with intelligence built for work | Microsoft Copilot Blog** (2026-11-17, already cited)
  - URL: https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work
  - Excerpt: **Code** will become generally available in the coming weeks, while **Copilot Managed Runtime** for securely hosting and managing apps is now generally available. And **Autopilot** is beginning to roll out to Frontier customers today. Plus,
- **Microsoft Ignite 2026 | Book of News** (2026-09-30, already cited)
  - URL: https://news.microsoft.com/events/ignite/2026/book-of-news
  - Excerpt: IT will be able to stay in control. Supported apps will be able to be published through Copilot Managed Runtime, extending existing Microsoft 365 identity, security and governance controls, with apps visible and managed in the Microsoft 365
- **November 2026 announcements - Partner Center announcements | Microsoft Learn** (2026-11-25, already cited)
  - URL: https://learn.microsoft.com/en-us/partner-center/announcements/2026-november
  - Excerpt: Top Microsoft Ignite announcements include: * [The new Microsoft Copilot](https://microsoft.com/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) introduces one home for Chat, Co
- **Microsoft Ignite 2026 Copilot: What Is Live and What Is Not** (2026-11-21, new URL)
  - URL: https://promptwises.com/news/microsoft-ignite-2026-copilot
  - Excerpt: **Update (21 December 2026):** **Copilot Code is now generally available.** Microsoft 365 message center post MC1587361 (10 December, visible to tenant admins) extends it beyond Frontier to users with a Microsoft 365 Copilot licence who are
- **Partner Center announcements - Partner Center announcements | Microsoft Learn** (undated, new URL)
  - URL: https://learn.microsoft.com/en-us/partner-center/announcements
  - Excerpt: | **Workspace** | **December 2026 announcements** | **Announced** | | --- | --- | --- | | General | [CSP Program Guide clarifications take effect January 19, 2027](2026-december#24) | December 21 | | General | [Microsoft 365 A2 and Copilot 
- **November 2026 announcements - Partner Center announcements | Microsoft Learn** (undated, new URL)
  - URL: https://learn.microsoft.com/en-us/partner-center/announcements/2026-november?wt.mc_id=9els5i3fnk
  - Excerpt: - **Copilot in 30** trial extension: Building on strong momentum, the [Copilot in 30](https://aka.ms/Copilotin30Kit)trial offer is extended through March 31, 2027, giving CSP partners more time to help customers experience Copilot and turn 
- **Microsoft Ignite recap: Key takeaways for AI Business Solutions partners** (2026-11-19, new URL)
  - URL: https://microsoftpartners.microsoft.com/abs/Blog/?title=Microsoft+Ignite+recap:+Key+takeaways+for+AI+Business+Solutions+partners
  - Excerpt: Top announcements from this year’s event include: * [**The new Copilot**](https://microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) brings together one Home f
- **Leading Frontier Transformation together at Microsoft Ignite 2026 ** (2026-11-18, new URL)
  - URL: https://partner.microsoft.com/en-US/blog/article/microsoft-ignite-2026
  - Excerpt: Your partner benefits package is a great way to get started as Customer Zero. Exclusive to Microsoft partners, these packages combine discounted software licenses, Azure credits, and support to reduce costs, accelerate solution development,
