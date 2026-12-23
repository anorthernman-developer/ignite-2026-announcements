# Microsoft Ignite 2026: Additional Announcements and Status Checks

## Executive Summary

- **Catalogue is incomplete:** The official SQL team’s post-event review identifies several Ignite tool announcements, but I cannot establish that each is absent from *all* 133 excluded pages. Treat the table below as **overlap-unverified candidates**, not a finished de-duplicated catalogue. [1] [1] [1]
- **SQL tooling changed before the requested cutoff:** SqlPackage 170.6 was previewed at Ignite and reached general availability on **24 November**, according to Microsoft—not after 22 December. [1]
- **Hosted agents on customer AKS:** Microsoft says public preview began **4 December**. This is an update to an already-covered announcement, not a new catalogue entry and not a post-22 December change. [5]
- **Copilot Code:** I did not find a Microsoft blog or Learn announcement of its GA published after 22 December. A third-party archive reproduces an earlier Microsoft Message Center notice describing GA rollout; that reproduction is not independently verified here on an official public page. [7]
- **Government and Teams roundups are leads, not automatically Ignite announcements:** Their publication after Ignite does not, by itself, prove that every feature was announced at the event. [3] [4]

## Candidate SQL announcements

The following records are explicitly identified as new at Ignite in Microsoft’s SQL year-in-review. **Their overlap with the excluded sources has not been fully resolved.** All dates below mean “available or in the stated status by 10 December 2026,” unless a more specific date is given; the review does not establish the exact initial availability date or geographic coverage. “Not specified” means not specified in the cited announcement, not that no prerequisites or restrictions exist.

**Common official source:** Microsoft SQL team, Year in Review: Microsoft SQL updates in 2026, published **10 December 2026**. [1] [1]

| Product family / product | Capability and short description | Status and availability | Regions; audience; licensing prerequisites |
|---|---|---|---|
| Microsoft SQL / SQL Server Management Studio (SSMS) | Bring Your Own Model for GitHub Copilot, including models hosted through Foundry Local. | Preview by 10 December. | Regions and licensing not specified; SSMS and GitHub Copilot users. [1] |
| Microsoft SQL / SSMS | Create a local Azure SQL Database development container from SSMS. | Preview by 10 December. | Regions and licensing not specified; SQL developers using SSMS. [1] |
| Microsoft SQL / SSMS | Hot Exit, an SSMS editing capability. | Preview by 10 December; the review does not describe its detailed behavior. | Regions and licensing not specified; SSMS users. [1] |
| Microsoft SQL / SSMS | Improved BACPAC/DACPAC creation and deployment wizards. | Preview by 10 December. | Regions and licensing not specified; database developers and administrators using SSMS. [2] [1] |
| Microsoft SQL / SSMS and Fabric Database Hub | Integrate SSMS with Fabric Database Hub, including creating Fabric SQL databases. | GA by 10 December. | Regions and licensing not specified; SSMS and Fabric database users. [1] |
| Microsoft SQL / MSSQL extension for Visual Studio Code | Query Performance Dashboard brings Query Store insights into VS Code. | Preview; shipped in extension v1.48 on **17 November**. | Regions and licensing not specified; SQL developers using VS Code and Query Store. [1] |
| Microsoft SQL / Data API builder | Redeploy an existing deployment to apply configuration changes, rather than creating a new deployment. | Announced at Ignite; release status and exact date not specified in the review. | Regions and licensing not specified; developers deploying Data API builder. [1] |
| Microsoft SQL / Data API builder | Run Data API builder locally through its CLI as an alternative to Docker. | Announced at Ignite; release status and exact date not specified in the review. | Regions and licensing not specified; local developers. [1] |

The same SQL review identifies **SqlPackage 170.6** as an Ignite preview that became GA on 24 November. It is a useful historical status update, but it is not evidence of a change after 22 December. The review lists several DacFx and SqlPackage capabilities across the 170.x series, so it would be misleading to attribute every listed capability specifically to 170.6. [1]

## December Status Checks

| Announcement | Best-supported status and timing | Scope and verification |
|---|---|---|
| Foundry Agent Service: hosted agents on a customer’s AKS cluster | **Public preview since 4 December 2026.** | Microsoft’s hosted-agents Ignite post supplies the update. That page is on the exclusion list; this is reported only because the question specifically asks for follow-up status. It predates 22 December. [5] |
| Copilot Code | Microsoft’s roadmap was already reported as **Rolling out**, with GA targeted for December. An archived copy of Message Center notice MC1587361 describes the GA rollout; the notice itself predates 22 December. | **Not verified on an official public Microsoft blog or Learn page after 22 December.** The official roadmap item is the relevant tracker. A rollout status is not proof that every eligible tenant has received the feature. [6] [7] |

I found **no verified status change dated 23 December** in the evidence available for this report. That is not proof that no such change occurred.

## Government and Teams Follow-up Leads

Microsoft’s Copilot for Government update, published **21 December 2026**, reports several government-cloud changes: Work IQ personalized responses were rolling out to GCC, GCC High and DoD; the unified Copilot experience across Teams chats, channels, calls and meetings was available in those clouds; and intelligent meeting recap was available in DoD. Microsoft also says PowerPoint Live slide explanations were available in all three clouds to users with a Microsoft 365 Copilot license. The post does **not**, in the cited passages, establish that each was announced at Ignite, so these are not included in the Ignite catalogue above. [3] [3] [3] [3] [3]

The official Teams October–December roundup, published **4 December 2026**, covers a broad quarterly collection and says features are GA unless otherwise noted. Its date range includes pre-Ignite material; an individual feature needs an Ignite link and an exclusion check before it can be counted here. [4] [4] [4]

## Synthesis

This is a **partial research result**, not an exhaustive de-duplicated catalogue. The highest-priority next step is an item-by-item comparison of the SQL candidates with the excluded database, developer-tool and general Ignite pages. Government-cloud rollouts require a separate link back to an Ignite announcement; their availability in a December roundup alone is insufficient. No additional non-duplicative, officially verified entries are established here for the other requested areas, including Security Copilot, Power Automate, Exchange Online, Visual Studio and .NET, Viva, and the specified industries. That is an evidence gap, not a finding that no announcements exist.

## References

1. *Year in Review: Microsoft SQL updates in 2026 - Azure SQL Dev Corner*. https://devblogs.microsoft.com/azure-sql/year-in-review-microsoft-sql-updates-in-2026/
2. *What's new across Microsoft SQL at Microsoft Ignite 2026 - Azure SQL Dev Corner*. https://devblogs.microsoft.com/azure-sql/whats-new-across-microsoft-sql-at-microsoft-ignite-2026
3. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
4. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
5. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
6. *RM571887 - Microsoft Copilot (Microsoft 365): Copilot Code | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/RM571887?from=1&to=2
7. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
