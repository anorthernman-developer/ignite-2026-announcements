# Microsoft Ignite 2026: Announcement Cross-Check and Follow-Ups

## Executive Summary

- **This is a partial catalogue, not an exhaustive inventory.** Several promising official product posts were identified, but their individual capabilities have not all been reconciled against the 148 excluded pages. Treat the candidate rows below as a review queue, not a verified net-new count. [1] [2]
- **Database security is a substantial candidate area.** A November 25 Microsoft post explicitly attributes nine Azure SQL, PostgreSQL and HorizonDB security enhancements to Ignite, with a mixture of GA and preview statuses. Overlap with excluded database roundups still needs checking. [1]
- **Azure Monitor has additional detail to reconcile.** Its agent-observability post identifies public previews for cross-agent debugging and trace analytics, plus private preview for inspecting image, PDF and audio interactions. The excluded Monitor and Foundry roundups may cover some of these. [2] [2] [2]
- **Copilot Code has conflicting-strength evidence, not a new January confirmation.** Microsoft Learn describes a gradual rollout; an independent Message Center archive reproduces a December 10 notice describing GA rollout from mid-December. I found no Microsoft blog or Learn announcement dated January 1 confirming a new status. [10] [10] [12] [12]
- **Foundry hosted agents on customer-owned AKS reached public preview on December 4.** That is an end-of-year update to the Ignite plan, not evidence of GA. [19]
- **Government and desktop rollouts need careful attribution.** A December government post reports GCC, GCC High and DoD availability for several features; the Azure Virtual Desktop December release notes describe a regional-default rollout. Those pages do not establish that every listed change was a new Ignite announcement. [3] [3] [9]
- **Excluded-page quotations are separated below.** Azure API Management, Azure Arc and Azure Catalyst capabilities are listed for row-by-row exclusion checks, not counted as new discoveries. [4] [6] [5]

## Scope and evidence standard

**The key distinction is between an official product update and a demonstrably new, uncovered Ignite announcement.** The catalogue is limited to information available by **January 1, 2027**, and separates three categories: candidate capabilities from unexcluded Microsoft pages; later availability information about already-covered announcements; and a quoted cross-check of excluded pages. A capability appearing on an excluded page is not made new merely by finding another URL for it.

The database-security roundup provides a direct event link: **“At Microsoft Ignite 2026, we announced nine security enhancements”** across the three named database products. Its date is November 25. [1] [1] The Azure Monitor post likewise states that **“At Microsoft Ignite 2026, Azure Monitor and Microsoft Foundry expand agent observability”**; it is dated November 17. [2] [2]

**Limits:** The candidates below have official Microsoft support for the capability and status, but a complete capability-by-capability comparison with every excluded source remains outstanding. Dates such as “now” mean *as of the source publication date*, not independently verified availability on January 1. “Not stated” means the cited page does not specify the detail; it does not imply worldwide availability or free licensing. No source published after December 31 was identified that establishes a further status change.

## Security, identity and endpoint management

**The strongest uncovered-source lead is Microsoft’s database-security follow-up, but its nine entries are not yet certified as distinct from all excluded database pages.** Each row below has an official Ignite attribution and a source-stated status; do not count a row as incremental until it has been reconciled with the excluded SQL, PostgreSQL and HorizonDB roundups.

All rows in this table share the same **official source and date**: Azure database security follow-up, November 25, 2026. The audience is database administrators, security administrators and developers. Unless stated otherwise, the post does **not** specify regions or licensing prerequisites; availability is “now” as of publication. [1] [1]

| Product family / product | Capability and short description | Status and availability | Audience / prerequisites |
|---|---|---|---|
| Azure data / SQL Database | AES-256 customer-managed keys for transparent data encryption. | GA by Nov. 25. | SQL security administrators; regions and licensing not stated. [1] |
| Azure data / SQL Database | Suspend and resume TDE scans to schedule encryption work around workload demand. | Public preview by Nov. 25. | Database operators; regions and licensing not stated. [1] |
| Azure data / SQL Database | Regular-expression dynamic data masking for more precise sensitive-data rules. | GA by Nov. 25. | Database and data-security teams; regions and licensing not stated. [1] |
| Azure data / SQL Database | Database-level managed identity for authentication to supported Azure services. | Public preview by Nov. 25. | Database and identity administrators; supported services, regions and licensing not specified in the roundup. [1] |
| Azure data / PostgreSQL Flexible Server | Migrate VNet-integrated servers to a private-endpoint-capable configuration. | GA by Nov. 25. | Database and network administrators; regions and licensing not stated. [1] |
| Azure data / HorizonDB | Private Link and private endpoints, with an option to disable public network access. | GA by Nov. 25. | Database and network administrators; regions and licensing not stated. [1] |
| Azure data / HorizonDB | Customer-managed keys for encryption at rest through Azure Key Vault. | Public preview by Nov. 25. | Security and database administrators; Azure Key Vault required; regions and licensing not stated. [1] |
| Azure data / HorizonDB | Microsoft Entra authentication for centralized database identities. | GA by Nov. 25. | Identity and database administrators; Entra required; regions and licensing not stated. [1] |
| Azure data / HorizonDB | User-assigned managed identities for integration with supported Azure services. | GA by Nov. 25. | Identity and database administrators; regions and licensing not stated. [1] |

The source says all nine were announced at Ignite, but this does not prove all nine were absent from the excluded pages. In particular, the Azure SQL year-in-review and PostgreSQL Ignite roundup are excluded; resolving overlaps is a prerequisite to a final count.

**Security Copilot, Defender, Purview, Entra and Intune:** I did not establish a separate, unexcluded Ignite-specific capability with enough evidence to classify it as net new. This is a coverage gap, not a finding that those products had no announcements. The December government roundup reports several related releases, but it does not itself tie each one to an Ignite announcement. [3]

## Collaboration, business apps and industries

**A later Teams developer recap exists, but it points back to an excluded feature-release post.** It says, “At Microsoft Ignite 2026, Natalie, Umang and Ricky from the Teams Agent Platform team showed what developers can build when AI agents work as teammates in Microsoft Teams.” Its HTML widgets are described as public preview, and Socket Mode as preview. Because the recap directs readers to the excluded original release post, these should not be counted as distinct without a line-by-line comparison. The unexcluded recap was published **December 16, 2026**: https://devblogs.microsoft.com/microsoft365dev/ignite-2026-recap-building-ai-agents-that-work-with-your-team. [13] [13] [13] [13]

Microsoft’s Teams October–December roundup, published **December 4**, is useful for product coverage and states that listed features are GA unless noted. It includes Teams Phone, meetings, administration and platform features, but the roundup alone does not establish that each was announced at Ignite or absent from excluded pages. It is therefore not a licence to add the entire monthly release list. [18] [18] [18]

### Government-cloud availability to check

The Copilot for Government update of December 21 reports the following availability. **These are official government-cloud updates, not verified new Ignite catalogue rows:**

| Product / capability | Source-reported status, date and cloud | Audience / prerequisite |
|---|---|---|
| Work IQ / personalized responses and memory | Rolling out on Dec. 21 to **GCC, GCC High and DoD**. | Government Copilot users; detailed licence not stated in the post. [3] [3] |
| Teams / unified Copilot across chats, channels, calls and meetings | Available by Dec. 21 in **GCC, GCC High and DoD**. | Government Teams users; licence not stated in the post. [3] |
| Teams / intelligent meeting recap | Available by Dec. 21 in **DoD**. | Government meeting participants; licence not stated in the post. [3] |
| Teams / Facilitator | Rolling out by Dec. 21 in **GCC**. | Government meeting participants; licence not stated in the post. [3] |
| PowerPoint Live / explain selected slide text | Available by Dec. 21 in **GCC, GCC High and DoD**. | Requires a **Microsoft 365 Copilot licence**. [3] |
| Viva Insights / Copilot Analytics | Updated in GCC and available in GCC High by Dec. 21. | Eligible organizations; exact licence not stated in the post. [3] |

**Power Automate, Power Pages, Copilot Studio, Exchange Online and Viva:** No additional capability is included as net new here without a demonstrated Ignite link *and* exclusion check. The December Copilot Studio roundup reports agent accounts in Frontier preview, whereas an excluded Ignite post had described a December public-preview target; the difference deserves investigation rather than an assumed transition to GA. [22] [20]

**Industry coverage:** Microsoft’s December 14 healthcare and life-sciences recap discusses healthcare applications of Ignite Copilot and agent announcements; the features shown in the inspected passages link back to excluded sources. [16] [16] Its December 15 manufacturing recap says, “At Microsoft Ignite, experts from leading manufacturing, mobility, and industrial companies … shared their stories and insights”; it is not, on that evidence, a separate product launch. [15] [15] No distinct, sufficiently verified retail or financial-services Ignite capability is included.

## Azure, data and developer platforms

**Azure Monitor’s focused Ignite article is a second promising source, but the following rows remain overlap-check candidates.** All share the official Azure Monitor agent-observability post, November 17, 2026. The audience is agent developers, SREs and IT operators. The post does not give a complete region or licensing list. [2] [2]

| Product family / product | Capability and description | Status / availability | Prerequisites and constraints |
|---|---|---|---|
| Azure observability / Monitor and Foundry | Cross-agent debugging connects telemetry across supported runtimes using OpenTelemetry. | Public preview at publication. | Supported runtime telemetry; regions and licence not stated. [2] [2] |
| Azure observability / Application Insights | Inspect images, PDFs and audio in agent interactions. | Private preview at publication. | Applicable agent telemetry and content controls; regions and licence not stated. [2] [2] |
| Azure observability / Monitor Tracing Platform and Trace Analytics | Stitch traces across resources and compare healthy and failing transactions. | Public preview at publication. | Onboarding required; regional restrictions apply, but the roundup does not enumerate them. [2] [2] |
| Azure observability / Monitor and Foundry | Observe and evaluate agents hosted outside Foundry, including on AWS and Google Cloud. | GA at publication. | Instrument compatible traces to Application Insights and register agents with Foundry; licence and regions not stated. [2] |

**Azure Virtual Desktop follow-up:** The regional host-pool article, November 23, adds operational detail: regional host pools were expanding to 12 named regions, while the planned retirement of *new* geographical host pools had no announced date and existing pools remained supported. [8] [8] [8] Microsoft’s December 18 Learn update says the portal default was beginning a phased change in **23 regions**, expected to reach all customers by the end of January 2027; existing pools are unaffected. The post does not itself establish that the regional expansion was a distinct Ignite announcement, so it is not counted in the candidate catalogue. [9] [9]

**AKS, Container Apps, Fabric, Visual Studio and .NET:** The found product-team material overlaps with excluded Ignite roundups or the Book of News, and no new, independently reconciled capability is claimed here. In particular, Azure SQL local development is explicitly in the excluded Book of News and is not an incremental Visual Studio or developer-tool announcement. [17] [17]

## Later availability and excluded-page cross-check

### Status and rollout updates

| Product / capability | Change or qualification by January 1 | Audience, prerequisites and source |
|---|---|---|
| Foundry Agent Service / hosted agents on customer-owned AKS | Ignite targeted early-December public preview; Microsoft’s update says **public preview since December 4, 2026**, not GA. | Agent platform teams operating their own AKS. Microsoft Foundry Blog, published Nov. 18 and subsequently updated. [19] [21] |
| Microsoft Copilot / Copilot Code | A third-party archive of Microsoft Message Center notice **MC1587361**, dated Dec. 10, says GA expansion begins as a phased **Standard Release in mid-December**, with **Deferred Release beginning mid-January 2027**. This is a reported December rollout, not a status change *after* Dec. 31. | Eligible users need a Microsoft 365 Copilot licence and applicable spending policy. Archive; **not independently verified on the authenticated Microsoft Message Center page**. [12] [12] [12] |
| Microsoft Copilot / Copilot Code | Microsoft Learn says the product is rolling out gradually; it does not in the cited page announce a new post-Dec. 31 GA event. | Work accounts need an eligible licence and enabled Copilot Credits spending policy; the FAQ says Education and GCC tenants are not currently supported. Overview, updated Dec. 15; FAQ, page date not established here. [10] [10] [11] |

The archive’s GA wording and Microsoft Learn’s gradual-rollout wording can coexist, but neither shows that every eligible tenant has access. The archive is a third-party reproduction, so its GA claim is explicitly flagged as such. No Microsoft blog or Learn page dated **January 1, 2027** was established as a separate GA announcement.

### Quoted exclusion checks — not additional catalogue rows

The following are **already covered** by excluded roundups. Short quotations retain the source’s status wording so reviewers can compare individual rows; they are not a complete transcription of those pages.

| Excluded product / capability | Exact source wording and status | Official excluded source / date |
|---|---|---|
| Azure API Management / Azure AI Gateway | “Azure AI Gateway is now generally available.” | API Management Ignite roundup, Nov. 17. [4] [4] |
| Azure API Management / Agent 365 integration | “Microsoft Agent 365 integration with Azure API Management and Azure AI Gateway” is “now generally available.” | Same roundup, Nov. 17. [4] |
| Azure API Management / Unified Model API | “Unified Model API … now generally available in Azure API Management v2 SKUs.” | Same roundup, Nov. 17. [4] |
| Azure API Management / Applications | “Applications feature … now available in public preview” on supported tiers. | Same roundup, Nov. 17. [4] |
| Azure Arc / GCP connector | “Google Cloud (GCP) connector (generally available).” | Azure Arc Ignite roundup, Nov. 17. [6] |
| Azure Arc / Kubernetes onboarding | “Kubernetes Onboarding Solutions (Public Preview).” | Same roundup, Nov. 17. [6] |
| Azure Arc / Machine Inventory | “Machine Inventory (preview).” | Same roundup, Nov. 17. [6] |
| Azure Arc / agent upgrades | “Azure Arc automatic agent upgrade (generally available).” | Same roundup, Nov. 17. [6] |
| Azure Catalyst / migration workload coverage | The table says “all public preview unless noted as GA”; it lists SQL migration waves, MongoDB assessment, file shares, Oracle assessment, containers and BizTalk. | Azure Catalyst Ignite roundup, Nov. 17. [5] [5] |
| Azure Catalyst / rulebooks and BYOM | “Rulebooks, now generally available” and “Bring-your-own-model (BYOM), now generally available.” | Same roundup, Nov. 17. [5] |
| Azure Catalyst / Trusted Launch migration | “Direct migration to Trusted Launch is now generally available for eligible VMs.” | Same roundup, Nov. 17. [5] |

The excluded Azure Firewall post, dated November 17, names five Premium add-on capabilities, but the inspected passage does not quote their release status. They are therefore **not** added to this status-qualified cross-check. [7] [7]

## Synthesis

**Use the candidate tables as a reconciliation queue, not as a final announcement count.** Across the three main decision dimensions:

1. **Evidence of event linkage:** The database-security and Monitor posts explicitly identify Ignite; the monthly Teams and government posts establish product updates but do not individually tie every update to Ignite. [1] [2] [3]
2. **Release maturity:** Database features range from GA to public preview; Monitor additionally has private preview. Test preview features separately from production-ready GA features, and verify regions and licences before planning deployment. [1] [2]
3. **Incrementality:** A new source URL is not a new announcement. Reconcile each candidate against the excluded database, Monitor and Foundry pages and the Book of News before publishing a de-duplicated total. The explicit cross-check above prevents several known duplicates. [4] [5]

For immediate planning, verify Copilot Code access and spending policy in the tenant rather than assuming rollout completion; evaluate AKS-hosted agents as a **preview**; and retain existing AVD geographical host pools until Microsoft issues a deprecation timeline. [10] [11] [19] [8] The remaining searches—especially separate Security Copilot, Power Automate, Exchange, Visual Studio, .NET and industry follow-ups—require further review before this can be called comprehensive.

## References

1. *What's new in Azure database security: stronger encryption, simpler identity, and networking | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-azure-database-security-stronger-encryption-simpler-identity-and-ne/4575935
2. *Agent observability in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966
3. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
4. *What's new in Azure API Management at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194
5. *Azure Catalyst at Ignite 2026: Unified, agent-led modernization*. https://techcommunity.microsoft.com/blog/azuremigrationblog/azure-catalyst-one-connected-agent-led-modernization-experience-across-apps-data/4573988
6. *Govern, Secure, and Operate Anywhere with Azure Arc | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurearcblog/govern-secure-and-operate-anywhere-with-azure-arc/4573259
7. *Secure AI. Secure with AI. Introducing the next chapter of Azure Firewall. | Microsoft Community Hub*. http://techcommunity.microsoft.com/blog/azurenetworkingblog/secure-ai-secure-with-ai-introducing-the-next-chapter-of-azure-firewall-/4573399
8. *Expanding regional host pools in Azure Virtual Desktop and the path forward*. https://techcommunity.microsoft.com/blog/azurevirtualdesktopblog/expanding-regional-host-pools-in-azure-virtual-desktop-and-the-path-forward/4574201
9. *Whats New*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
10. *Copilot Code overview | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/overview
11. *Copilot Code common questions | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/code-faq
12. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
13. *Ignite 2026 recap: building AI agents that work with your team - Microsoft 365 Developer Blog*. https://devblogs.microsoft.com/microsoft365dev/ignite-2026-recap-building-ai-agents-that-work-with-your-team
14. *What’s new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779
15. *Top 5 manufacturing insights at Microsoft Ignite 2026: From data to decisions | The Microsoft Cloud Blog*. https://www.microsoft.com/en-us/microsoft-cloud/blog/manufacturing/2026/12/15/top-5-manufacturing-insights-at-microsoft-ignite-2026-from-data-to-decisions
16. *Post-Ignite 2026: What Copilot, Autopilot and Agent 365 mean for healthcare and life sciences | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/post-ignite-2026-what-copilot-autopilot-and-agent-365-mean-for-healthcare-and-li/4582104
17. *Microsoft Ignite 2026 | Book of News*. https://news.microsoft.com/events/ignite/2026/book-of-news
18. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650
19. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
20. *Build and manage business processes with Microsoft Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-and-manage-business-processes-with-microsoft-copilot-studio
21. *What's new in Foundry Agent Service at Ignite 2026 | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/?WT.mc_id=AZ-MVP-5000671
22. *Agent memory, MCP apps, and more | What's new in Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-mcp-apps-msagent-cli-and-other-powerful-agent-capabilities-in-microsoft-copilot-studio
