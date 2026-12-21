# Microsoft Ignite 2026: Preliminary Announcement Gap Review

## Executive Summary

- **This is a partial review, not a completed de-duplicated catalogue.** The candidates below have official Microsoft product-team sources, but an announcement-by-announcement comparison with all excluded pages remains incomplete.
- **Azure Monitor candidates:** Microsoft’s Ignite roundup describes GA OpenTelemetry onboarding and AKS control-plane metrics. Treat these as *provisional additions* until checked against every excluded source. [1]
- **Status changes after 16 December:** No qualifying change was established from an official source in the evidence available. This is a verification gap, not proof that none occurred.
- **Copilot Code:** The available evidence does not establish a Microsoft blog or Learn GA announcement published after 16 December. A third-party roadmap mirror reports a December rollout; that report is **not first-party verification**. [7] [6]
- **Foundry on customer AKS:** Microsoft’s reported public preview date was **4 December**, before the requested status-change window. It should not be presented as a post-16 December change. [8]
- **Avoid recap duplication:** The Book of News already covers, among other things, Azure SRE Agent’s Teams integration and cross-agent communication, and the core Integrated Security Operations Center. Those are not net-new entries merely because another team recaps them. [3] [3]

## Provisional Product-Team Candidates

These entries are tied to Ignite and have official sources, but **their absence from all 128 excluded pages has not been verified**. They are therefore leads for the requested catalogue, not a claim of exhaustive or definitive net-new coverage. “Not established” means the available evidence does not support filling the field; it does not mean the product has no restriction.

| Product family | Product | Capability and description | Status, date and regions | Audience and licensing | Official source and publication date |
|---|---|---|---|---|---|
| Azure | Azure Monitor | OpenTelemetry onboarding for applications on Azure VMs, scale sets and AKS | **GA** at announcement; precise date and regions not stated in the material reviewed | Application and platform operators; licence prerequisites not established | Microsoft Tech Community, 17 November 2026 [1] |
| Azure | Azure Monitor / AKS | AKS control-plane metrics | **GA** at announcement; precise date and regions not stated in the material reviewed | AKS operators; licence prerequisites not established | Microsoft Tech Community, 17 November 2026 [1] |
| Azure integration | Azure Logic Apps | Built-in connector catalogue and regional rollout | **Status, exact availability dates and regional coverage not established** | Logic Apps developers and operators; licence prerequisites not established | Microsoft Tech Community, 17 November 2026 [2] |

Microsoft’s Book of News separately describes Azure Monitor health models as GA and natural-language capabilities in Azure Monitor; those are not added as separate findings here. It also covers Azure SRE Agent’s preview integrations, so those should be excluded unless a genuinely distinct capability or later qualifying status change is established. [3]

## Status Changes Since 16 December

**No qualifying status transition is confirmed in this review.** In particular:

- **Copilot Code:** Do not equate a roadmap item marked “Rolling out” with a verified Microsoft blog or Learn announcement of GA after 16 December. The roadmap mirror is secondary; the available Microsoft Learn page does not itself establish the requested post-cutoff announcement. [7] [6]
- **Foundry hosted agents on a customer’s AKS:** The Microsoft Foundry source reports preview availability from **4 December**, so that development falls outside the requested post-16 December window even though it is useful context. [8]

A current, first-party dated change record would be needed to add either item as a confirmed post-cutoff transition. The Microsoft 365 Message Center evidence located for Copilot Code was not independently verified on an official Microsoft page.

## Coverage Gaps and Follow-ups

The available evidence does not support a complete negative or positive finding for **Security Copilot, Power Automate, Power Pages, Exchange Online, Visual Studio, .NET, Teams, Viva, Purview, Intune, Windows 365, Azure Virtual Desktop, Fabric, industry-specific solutions, or GCC/GCC High**. Monthly updates and post-event roundups require item-level checks: a November release is not necessarily an Ignite announcement, and a later recap is not necessarily a new release.

For example, the Copilot Studio November change log lists several releases but does not itself establish which were announced at Ignite or absent from the excluded pages. The healthcare follow-up discusses previously announced general-purpose Copilot and Agent 365 capabilities; it does not by itself establish a distinct healthcare product announcement. [4] [5]

## Synthesis

Use the table as a **verification queue**, not as a completed inventory. Before relying on it, compare each capability—not just its source URL—with every excluded page; confirm the original announcement date, deployment status, regional availability and licensing from official documentation; then separately check for dated changes after 16 December. Until that work is complete, an unlisted area or an unconfirmed status change should not be interpreted as absent.

## References

1. *What's new in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/whats-new-in-azure-monitor-at-ignite-2026/4573974
2. *What’s new in Logic Apps Automation at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/what%E2%80%99s-new-in-logic-apps-automation-at-ignite-2026/4573645
3. *Microsoft Ignite 2026 | Book of News*. https://news.microsoft.com/events/ignite/2026/book-of-news
4. *What's new in Copilot Studio - Microsoft Copilot Studio | Microsoft Learn*. https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
5. *Post-Ignite 2026: What Copilot, Autopilot and Agent 365 mean for healthcare and life sciences | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/post-ignite-2026-what-copilot-autopilot-and-agent-365-mean-for-healthcare-and-li/4582104
6. *Copilot Code | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code
7. *RM571887 - Microsoft Copilot (Microsoft 365): Copilot Code | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/RM571887?from=1&to=2
8. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
