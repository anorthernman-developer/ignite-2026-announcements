# Ignite 2026: Net-New Product Announcement Catalogue

## Executive findings

- **Smallest defensible addition**: Two distinct capabilities are supported by unlisted official product posts: Azure DocumentDB's Arc-enabled deployment and GitHub Copilot activity streaming to Agent 365. Keep these separate from the Ignite pages already listed as covered.
- **DocumentDB deployment flexibility**: Azure DocumentDB on Azure Arc-enabled Kubernetes is in public preview, aimed at keeping document workloads near applications and data. Treat the geography, license and precise availability date as undisclosed, not implied.
- **Copilot activity auditability**: GitHub says enterprises can stream activity from Copilot clients into Agent 365 for review alongside other AI workloads. The changelog marks the release on November 17, 2026, but gives no regions or licensing prerequisites.
- **Foundry overlap risk**: Separate unlisted Foundry posts describe browser automation and hosted-agent network/governance features, but they sit in the same product area as the expressly excluded Foundry Agent Service roundup. I list them as overlap-sensitive, not as confirmed net-new entries.
- **No confirmed post-November 30 transition**: I found no official source establishing a status change after November 30 through December 1. A November 24 Copilot roundup gives an unidentified feature's tentative GCC/GCC-High rollout timing; it does not establish a GA transition.
- **Requested product areas**: The official pages for many named areas, including Intune, Windows 365, Purview, Viva Engage, Defender/Sentinel, Azure Monitor, AKS and Azure Container Apps, are in the supplied covered-source list. I do not repeat those announcements here; searches did not establish another distinct, unlisted official announcement for the remaining requested areas.

## Distinct unlisted announcements

| Product family | Product | Capability and short description | Status | Availability date and regions | Audience | Licensing prerequisites | Official source and publication date |
|---|---|---|---|---|---|---|---|
| Azure databases | Azure DocumentDB | Deploy Azure DocumentDB on supported Azure Arc-enabled Kubernetes. This provides a way to keep document workloads close to applications and data where latency, data-locality or operational requirements matter, including datacenter, retail and industrial settings. The source mentions a second deployment option but does not identify it, so it is not catalogued as a separate capability. | Public preview. | Exact preview start date and regions are not stated; the post was published November 17, 2026. [20] | Use cases are described for datacenters, retail locations and industrial environments; a formal audience definition is not stated. | Not stated. | `https://devblogs.microsoft.com/documentdb/whats-new-azure-documentdb-ignite-2026/` - November 17, 2026. [20] |
| Developer tools and agent governance | GitHub Copilot activity in Microsoft Agent 365 | Stream GitHub Copilot agent activity from Copilot clients into Agent 365, where enterprises can review it alongside activity from other AI workloads. | Released; the changelog dates the release November 17, 2026. | November 17, 2026 release date; regions are not stated. | Enterprises and administrators. | Not stated. | `https://github.blog/changelog/2026-11-17-monitor-github-copilot-activity-through-microsoft-agent-365/` - November 17, 2026. |

The sources give release states but sparse deployment details. In particular, do not infer DocumentDB regions or a GitHub/Agent 365 license bundle from these announcements.

## Official posts with possible overlap against the covered Foundry roundup

These are official, post-event product posts, but their subject matter may already be represented in the listed Foundry Agent Service coverage. They are included here for auditability and should not be added as separate unique items unless the underlying covered page does not contain the same capability.

| Product | Capability | Status and timing | Regions, audience and licensing | Official source and publication date |
|---|---|---|---|---|
| Microsoft Foundry Agent Service | Browser Automation Tool, powered by Azure Playwright Workspaces, provides cloud browsers for agents working with internal portals, vendor consoles and legacy applications that lack APIs. | Generally available; post dated November 18, 2026. [16] | Regions and licensing are not stated. The described use cases are business applications and legacy systems. | `https://devblogs.microsoft.com/foundry/browser-automation-tool-ignite/` - November 18, 2026. [16] |
| Microsoft Foundry Agent Service | Hosted-agent networking and governance: shared subnet IPs and network egress controls; Azure Policy governance. | Shared subnet IPs and egress controls are GA; Azure Policy governance is public preview. Post dated November 18, 2026. [18] | Regions, audience and licensing are not stated in the source material. | `https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026/` - November 18, 2026. [18] |

## Post-event roundups and status check through December 1

A Microsoft Copilot monthly roundup dated November 24, 2026 says an unspecified feature rolled out to GCC in November and was coming to GCC-High in December. It also says the dates are tentative and subject to change. The available passage does not identify the feature, so it cannot be reliably assigned to a product capability or used as confirmation of a December GA date.

The other post-event Foundry roundup located was published November 24, but its exact URL is among the supplied covered pages; I therefore do not reproduce its announcements as new entries. [22]

As of the requested December 1, 2026 cutoff, I found no official post-November 30 source confirming that one of these Ignite announcements moved from preview to GA or giving a firm December GA date. The Copilot GCC-High timing above remains a tentative rollout statement, not a confirmed GA commitment.

## Scope and verification notes

I did not use third-party recaps as evidence for product capabilities. I found no qualifying unlisted official product post for Security Copilot, Teams, Power Automate, Power Pages, Copilot Studio, Exchange Online, Entra, Azure Virtual Desktop, Visual Studio or .NET, or a distinct healthcare, financial-services or public-sector launch. For many other named products, the corresponding product-team pages are explicitly included in the supplied covered-source list, so their announcement details are intentionally omitted here rather than repeated.

## References

1. *What's new in Azure Container Apps at Ignite'26 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-container-apps-at-ignite26/4573042
2. *Secure the data that fuels AI with Microsoft Purview | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266
3. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
4. *What’s New in Microsoft Copilot | November 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%E2%80%99s-new-in-microsoft-copilot--november-2026/4576395
5. *What's new in Work IQ at Ignite 2026: agents that get work done | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/whats-new-in-work-iq-at-ignite-2026-agents-that-get-work-done/4572219
6. *From conversations to intelligence: What's new for Viva Engage at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/Viva_Engage_Blog/from-conversations-to-intelligence-whats-new-for-viva-engage-at-microsoft-ignite/4572999
7. *What’s new in Power Platform: October/November 2026 feature update - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-apps/whats-new-in-power-platform-october-2026-feature-update
8. *What's new with Microsoft Perception at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/perception-blog/whats-new-with-microsoft-perception-at-ignite-2026/4571834
9. *What’s New in Microsoft Intune at Microsoft Ignite*. https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003
10. *Microsoft Ignite 2026: Introducing Dynamics 365 in Copilot - Microsoft Dynamics 365 Blog*. https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2026/11/17/microsoft-ignite-2026-introducing-dynamics-365-in-copilot/
11. *Ignite 2026: What's new in Microsoft Defender & Sentinel | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975
12. *Microsoft Ignite 2026 Recap: Celebrating Community, Connection, and the Power of Learning Together | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-ignite-2026-recap-celebrating-community-connection-and-the-power-of-le/4576748
13. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
14. *Microsoft Ignite 2026 | Live News*. https://news.microsoft.com/events/ignite/2026/live-news
15. *Azure Cosmos DB Developer Tools and AI Agent Integration*. https://devblogs.microsoft.com/cosmosdb/azure-cosmos-db-ai-agent-developer-tools/
16. *Browser Automation Tool in Microsoft Foundry : Ignite'26 Announcements | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/browser-automation-tool-ignite/
17. *Copilot at Microsoft Ignite: Expanding what’s possible with intelligence built for work | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work
18. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026/
19. *What's New? - Microsoft Fabric | Microsoft Learn*. https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new?pivots=fabric
20. *Azure DocumentDB at Microsoft Ignite 2026: What's New*. https://devblogs.microsoft.com/documentdb/whats-new-azure-documentdb-ignite-2026/
21. *What's new: SDK, WinUI, tools - Windows apps | Microsoft Learn*. https://learn.microsoft.com/en-us/windows/apps/whats-new/whats-new-for-developers
22. *What's new in Microsoft Foundry | Ignite 2026 | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026
23. *From Events to Decisions: Real-Time Logistics with Microsoft Fabric and Microsoft-Decision-1.1 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/analyticsonazure/from-events-to-decisions-real-time-logistics-with-microsoft-fabric-and-microsoft/4574666
24. *Monitor GitHub Copilot activity through Microsoft Agent 365 - GitHub Changelog*. https://github.blog/changelog/2026-11-17-monitor-github-copilot-activity-through-microsoft-agent-365/
25. *What's new in Azure Functions and Durable Task Scheduler at Microsoft Ignite 2026*. https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-functions-and-durable-task-scheduler-at-microsoft-ignite-2026/4573933
