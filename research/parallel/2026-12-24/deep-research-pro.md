# Microsoft Ignite 2026: Partial Announcement Catalogue

## Executive summary

- **Catalogue is incomplete:** I cannot reliably compare every capability with the **137-page exclusion set**, which is not available in the retained request context. The entries below are candidates, **not confirmed net-new additions**. Please resend the exclusion URLs to complete the comparison.
- **Kubernetes Center:** Microsoft described three management experiences as planned for Ignite, but did not specify their release dates, regions or licensing in the announcement. Its **16 November** publication qualifies for the requested pre-event exception because it expressly ties the features to Ignite. [1] [1] [1]
- **Foundry hosted agents on customer AKS:** Public preview began **4 December**, before the requested post-23 December change window. Microsoft’s update identifies it as preview, not GA. [3] [3]
- **Copilot Code:** Microsoft Learn says access is rolling out gradually; I could not verify a Microsoft blog or Learn GA announcement published **after 23 December**. An archived roadmap record already showed a December GA date and rolling-out status before that cutoff; it is not itself an official Microsoft page. [2] [4]
- **No post-23 December change established:** I found no verified status change in that narrow window for these two examples. This is not proof that none occurred elsewhere.
- **Coverage is not complete:** Teams and government monthly updates were found, but their contents have not been sufficiently matched to individual Ignite announcements and excluded sources to add them safely. [5] [6]

## Provisional catalogue: Kubernetes management

The following are distinct **candidate capabilities**, not a verified exhaustive or exclusion-cleared catalogue. Microsoft describes them as *planned for Ignite*; the article does not confirm that they shipped on the event date. For all three, the relevant audience is organizations managing Kubernetes clusters, particularly platform and operations teams. **Availability date and regions:** not stated. **Licensing prerequisites:** not stated. [1] [1] [1]

| Product family | Product | Capability and description | Status in announcement |
|---|---|---|---|
| Azure / Kubernetes | Kubernetes Center | **Multicluster update and insights:** identify upgrade blockers and coordinate cluster update runs through Fleet Manager workflows. | Planned for Ignite; release stage not stated. [1] [1] |
| Azure / Kubernetes | Kubernetes Center | **Monitoring insights:** inspect unhealthy nodes and pods and identify clusters missing Container Logs or Managed Prometheus coverage. | Planned for Ignite; release stage not stated. [1] [1] |
| Azure / Kubernetes | Kubernetes Center | **Fleet-backed resource placement:** manage distribution across member clusters through Fleet placement policies and related workflows. | Planned for Ignite; release stage not stated. [1] [1] |

**Official source for all three:** Introducing new experiences in Kubernetes Center at Microsoft Ignite 2026, published **16 November 2026**. [1] [1] The separate AI Manager item is not included as a net-new entry: its overlap with the excluded AKS and Foundry coverage needs checking.

## Status follow-ups

| Ignite announcement | Best-supported status | Date, audience and prerequisites | Source and qualification |
|---|---|---|---|
| Foundry Agent Service: hosted agents on an organization’s own AKS cluster | **Public preview**, not a verified GA announcement. | Preview began **4 December 2026**. Intended for teams operating their own AKS infrastructure; Microsoft specifies AKS Standard and a dedicated Kata node pool, with cluster and Foundry account in the same subscription and region. Supported regions and licensing are not established here. | Microsoft Ignite hosted-agents post, published **18 November 2026**, subsequently updated. This is a status follow-up, **not a post-23 December change** or a new catalogue entry. [3] [3] [3] |
| Microsoft Copilot Code | Microsoft Learn says **rolling out gradually**. The archived roadmap record says **GA date December 2026** and “Rolling out,” but is a third-party reproduction and does not establish a post-23 December official announcement. | The roadmap archive identifies worldwide standard multi-tenant cloud. Licensing and actual tenant availability should be confirmed separately; the Learn page warns that rollout can lag eligibility. | Copilot Code overview, updated **15 December 2026**; roadmap archive, last verified 23 December. **GA claim not independently verified on an official blog or Learn page after 23 December.** [2] [2] [4] |

## Unresolved coverage and synthesis

This partial result should **not** be used as a complete inventory. In particular, it does not establish the requested net-new announcements across Security Copilot, Teams, Power Automate, Power Pages, Copilot Studio, Purview, Intune, Windows 365, Azure Virtual Desktop, Fabric, Azure Monitor, AKS, Container Apps, Visual Studio, .NET, Exchange Online, Viva, Defender, Entra, licensing or the specified industries. The existence of a monthly roundup alone does not establish that each item was an Ignite announcement or absent from an excluded page.

**Next step:** resend the complete exclusion list. Each candidate must then be compared at the *capability* level—not merely by URL—against those pages and the Book of News, and checked for release status, regions, licensing and any change dated after 23 December. Until then, the three Kubernetes rows are leads rather than confirmed additions.

## References

1. *Introducing new experiences in Kubernetes Center at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/AzureInfrastructureBlog/introducing-new-experiences-in-kubernetes-center-at-microsoft-ignite-2026/4569688
2. *Copilot Code overview | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/overview
3. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
4. *RM571887 - Microsoft Copilot (Microsoft 365): Copilot Code | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/RM571887?from=1&to=2
5. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
6. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
