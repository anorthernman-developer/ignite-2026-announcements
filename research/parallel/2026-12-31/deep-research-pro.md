# Microsoft Ignite 2026: Additional Announcements and Status Changes

## Executive Summary

- **This is a partial catalogue, not an exhaustive exclusion check.** Three partner-product candidates appear in Microsoft’s December Windows 365 roundup, but their individual Ignite linkage and overlap with all excluded pages require further verification. [1] [1] [1]
- **Copilot Code is rolling out beyond Frontier.** A third-party archive of Microsoft’s December 10 Message Center notice reports a phased general-availability rollout; Microsoft Learn independently says rollout is gradual. Neither establishes a new Microsoft blog or Learn GA announcement published after December 30. [3] [3] [4]
- **Foundry hosted agents on customer-owned AKS entered public preview on December 4—not GA.** Microsoft’s later Learn FAQ still describes it as preview. [6] [7]
- **A December government-cloud update exists, but its connection to particular Ignite announcements is not established by that update alone.** It should not automatically be treated as an Ignite feature inventory. [9]

## Candidate additional announcements: Windows 365 and Azure Virtual Desktop

Microsoft’s Windows 365 November recap, published **December 4, 2026**, says: “As we wrap up an exciting year, we’re carrying the momentum from Microsoft Ignite 2026 into the holiday season.” Its partner section describes November updates. That establishes the roundup’s event context, but **does not unambiguously say every partner capability was announced at Ignite**. The following are therefore candidates rather than a verified complete incremental catalogue. All three are described on an official Microsoft page; their overlap against the entire exclusion list has not been established. [1] [1]

| Family / product | Capability and description | Status and availability | Audience and prerequisites |
|---|---|---|---|
| Windows 365 / Azure Virtual Desktop — **Liquidware FleetCTRL** | Centralized deployment, management, right-sizing and scaling, with Windows 365 image lifecycle management and batched rolling updates; runs in the customer’s Azure tenant or on premises. | **Preview**, reported December 4; regions not stated. | Cloud desktop administrators; licensing prerequisites not stated. [1] |
| Windows 365 — **Nerdio Manager for Enterprise 8.3** | Manage Enterprise and Flex licenses and move Enterprise Cloud PCs to Flex dedicated mode while preserving profiles, apps and OS state. | **Public preview**, reported December 4; regions not stated. | Cloud PC administrators; Enterprise or Flex context identified, but additional licensing prerequisites not stated. [1] |
| Windows 365 / Intune — **WorkspaceDNA Ring Zero and Ring AI** | Ring Zero tests app installation and launch on a production-like Cloud PC through Intune; Ring AI uses Windows 365 for Agents to test business workflows. | Introduced by the December 4 recap; **GA/preview status and regions not stated**. | Endpoint and application testing teams; Intune or Windows 365 for Agents is identified for the respective scenario; additional licensing not stated. [1] [1] |

**Source for all three rows:** the exact Microsoft recap URL above, published December 4, 2026. The excluded Windows 365 Ignite post mentions WorkspaceDNA as an ecosystem participant, so the distinction here is the specific Ring Zero/Ring AI testing functionality—not the partner’s participation generally. [2] [1]

## Status and availability checks

These entries concern products already covered by excluded Ignite sources; they are included **only as requested availability follow-ups**, not as additional announcements.

### Copilot Code

The Ignite Book of News described Code as available through Frontier and said GA would arrive in December. Microsoft Learn’s Copilot Code overview, updated **December 15, 2026**, describes a gradual rollout and says a work-account cloud session needs eligible access and a spending policy that includes Code. Personal-account local use is still described as preview. It does **not** itself state a GA announcement date. [5] [5] [4] [4]

A **third-party archive**, not an official Microsoft-hosted public page, reproduces Message Center notice **MC1587361**, published December 10. It reports that Code was reaching GA beyond Frontier for Microsoft 365 Copilot license holders enabled through a spending policy: **Standard Release begins mid-December 2026; Deferred Release begins mid-January 2027**, with phased availability. The archive links to the official tenant Message Center item, whose contents were not independently verified here. Treat the precise rollout schedule as **not independently verified on an accessible official Microsoft page**. [3] [3]

The excluded Microsoft 365 roadmap item was already identified in the request as **Rolling out**. No separate Microsoft blog or Learn page announcing Code GA **after December 30** was verified in the evidence reviewed. This is not proof that none exists. The applicable cloud region is not specified by the Learn overview cited above.

### Foundry hosted agents on customer-owned AKS

Microsoft’s Ignite follow-up states that the capability entered **public preview on December 4, 2026**; a Microsoft Learn FAQ updated **December 25** continues to call it preview. This is a December confirmation of the planned preview, **not a post–December 30 status change and not GA**. It lets developers run Foundry-hosted agent sessions on their own AKS cluster while Foundry remains the management and invocation plane. [6] [7]

The audience is agent builders and platform teams operating AKS. The documented prerequisites include **AKS Standard, Kubernetes 1.31 or later, a dedicated Azure Linux Kata-isolated node pool, and workload identity**; the Foundry account and cluster must share a region and the account, cluster and storage must share a subscription. The cited prerequisites do not provide a complete supported-region list. [8] [8]

For pricing, Microsoft says AKS compute, storage and networking are billed at ordinary Azure rates. The Foundry hosted-agent charge was not billed at the start of preview, but Microsoft says billing will begin during preview and pricing will be announced first. [7]

**Official sources:** Ignite hosted-agent post, published **November 18, 2026**, with a subsequent December 4 preview update; Microsoft Learn FAQ, updated **December 25, 2026**; and prerequisites, dated **December 3, 2026**. [6] [7] [8]

### Government clouds

A Microsoft public-sector update published December 21 reports, among other changes, **Facilitator rolling out in GCC**, **intelligent meeting recap available in DoD**, and **Viva Insights and Copilot Analytics available in GCC High**. The update does not itself identify these particular changes as Ignite announcements. They are consequently **not added to the catalogue** without a feature-by-feature link to Ignite. [9] [9] [9]

## Security and identity

No distinct Security Copilot, Purview, Defender, Entra or licensing announcement was verified as both Ignite-linked and outside the supplied exclusions. In particular, search results for the December Entra roundup and December Purview/Copilot governance recap point to pages explicitly excluded by the request; repeating their contents from another URL would not make them incremental. [10] [11]

## Microsoft 365, Windows and productivity

The Microsoft Teams October–December roundup was located, but it does not identify which of its individual features were announced at Ignite. The Teams developer follow-up describes HTML widgets and socket mode, but those capabilities already appear in an excluded Teams developer announcement, so they are not counted again. [12] [13] [14]

Beyond the candidate partner entries above, no additional Teams, Exchange Online, Intune, Viva or Windows 365 announcement is verified here as satisfying all exclusion and event-link conditions. This is a coverage limitation, not a finding that no such announcements exist.

## Power Platform and industry solutions

No additional Power Automate, Power Pages, Copilot Studio, healthcare, retail, financial-services or public-sector announcement was verified as both explicitly Ignite-linked and outside the exclusions. The December Copilot Studio roundup reports agent accounts in **Frontier preview**, but that roundup is itself excluded; its wording should not be silently equated with the broader public preview originally forecast for December. [15] [16]

## Azure, data and developer services

The December Azure Storage roundup, Azure Boost follow-up, SQL year-in-review and several database roundups located in the evidence are among the supplied exclusions. A Fabric year-in-review points back to the excluded Fabric Data Warehouse and Power BI Ignite posts; it does not by itself establish an additional eligible announcement. [17] [18] [19] [20]

No additional Azure Monitor, AKS, Azure Container Apps, Visual Studio, .NET, PostgreSQL, Redis, Blob Storage or Data Factory announcement is verified here as satisfying all the requested conditions. The Foundry AKS item above is a status follow-up to an excluded announcement, not a new catalogue item.

## Synthesis

**Do not treat the three candidate rows as a complete list.** The strongest evidence is Microsoft’s direct description of their capabilities; the weaker points are whether each was actually announced at Ignite and whether any of the other excluded pages already covered it. Missing statuses, regions and license details remain **unstated**, rather than assumed. [1]

For deployment planning, distinguish **GA rollout**, **public preview**, and **a proposed date**: Code has a reported phased GA rollout but the detailed schedule is supported here by an external Message Center archive; customer-owned AKS hosting is officially documented as preview; and government-cloud updates need explicit event linkage before inclusion. [3] [7] [9]

A complete answer would require checking the remaining product-team boards and December Learn and roadmap updates, then comparing each capability—not merely its source URL—against every excluded page. No claim is made here that those checks are complete.

## References

1. *What’s new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779
2. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
3. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
4. *Copilot Code overview | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/overview
5. *Microsoft Ignite 2026 | Book of News*. https://news.microsoft.com/events/ignite/2026/book-of-news
6. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
7. *Frequently asked questions about bring your own AKS (preview) - Microsoft Foundry | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agent-own-aks-faq
8. *Prerequisites and AKS requirements (preview) - Microsoft Foundry | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/hosted-agent-own-aks-prerequisites
9. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
10. *What's new in Microsoft Entra: December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra-december-2026/4556459
11. *Secure and govern Microsoft Copilot and Cowork: Ignite 2026 updates | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/secure-and-govern-microsoft-copilot-and-cowork-ignite-2026-updates/4580096
12. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650
13. *Ignite 2026 recap: building AI agents that work with your team - Microsoft 365 Developer Blog*. https://devblogs.microsoft.com/microsoft365dev/ignite-2026-recap-building-ai-agents-that-work-with-your-team
14. *New Capabilities for Building Digital Teammates in Microsoft Teams - Microsoft 365 Developer Blog*. https://devblogs.microsoft.com/microsoft365dev/new-capabilities-for-building-digital-teammates-in-microsoft-teams
15. *Agent memory, MCP apps, and more | What's new in Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-mcp-apps-msagent-cli-and-other-powerful-agent-capabilities-in-microsoft-copilot-studio
16. *Build and manage business processes with Microsoft Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-and-manage-business-processes-with-microsoft-copilot-studio
17. *Azure Storage innovations: Built to evolve for AI, cloud-native, and mission-critical applications | Microsoft Azure Blog*. https://azure.microsoft.com/en-us/blog/azure-storage-innovations-built-to-evolve-for-ai-cloud-native-and-mission-critical-applications
18. *What’s New in Azure Boost — Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/AzureCompute/what%E2%80%99s-new-in-azure-boost-%E2%80%94-ignite-2026/4582230
19. *Year in Review: Microsoft SQL updates in 2026 - Azure SQL Dev Corner*. https://devblogs.microsoft.com/azure-sql/year-in-review-microsoft-sql-updates-in-2026
20. *2026 in review: The Microsoft Fabric and Power BI stories that defined the year | Microsoft Fabric Community*. https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/2026-in-review-the-microsoft-fabric-and-power-bi-stories-that-defined-the-year/5468308
