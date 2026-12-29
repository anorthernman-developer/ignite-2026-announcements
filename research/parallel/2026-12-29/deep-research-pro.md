# Microsoft Ignite 2026: Additional Announcements and Status Changes

## Executive Summary

- **This is a partial catalogue, not a verified exhaustive inventory.** The source-by-source exclusion test is not complete across all 143 specified pages; the entries below are candidates, not a guarantee that none appears in an excluded page. [11]
- **Azure resilience:** Microsoft announced general availability of zonal resilience in Azure Infrastructure Resiliency Manager and a gated preview for regional resilience. These address different failure boundaries. [1] [1]
- **Azure governance:** The November 24 product-team roundup lists policy enrollments and IP filtering in public preview, and Service Groups management as generally available. The roundup frames them as part of its Ignite review, although the timing of each individual launch needs further reconciliation. [2] [2] [2]
- **Azure Arc:** A product-team Ignite roundup lists preview onboarding for Google Kubernetes Engine and Amazon EKS, among other hybrid-management capabilities. Cross-checking against the excluded Arc and infrastructure pages remains necessary. [3] [3]
- **Copilot Code:** An archived copy of Microsoft Message Center notice MC1587361 says the GA rollout began in mid-December for Standard Release, with Deferred Release beginning in mid-January 2027. The archive is **not an official Microsoft page**; Microsoft Learn confirms a gradual rollout and eligibility requirements but does not itself provide a dated GA announcement in the material reviewed. [10] [10] [7]
- **Foundry on customer-managed AKS:** Microsoft says public preview began **December 4**, following the Ignite limited-preview announcement. This is a retrospective status update, not evidence of a change after December 28. [9] [6]
- **No verified post–December 28 status change:** The evidence reviewed does not establish an additional change on December 29. Absence of a result is not proof that no change occurred.

## Scope and evidence

The catalogue is limited to product-level candidates tied to Ignite or to a Microsoft post explicitly gathering Ignite announcements. A newer article covering an already-excluded announcement does **not**, by itself, make that announcement eligible. Status changes are discussed separately because the request expressly asks for follow-ups even to previously covered announcements.

The independent event inventory identifies **93 announcements across 24 product areas**, but was last updated November 18; it cannot establish completeness for late-November or December follow-ups. [11] The Microsoft Teams October–December roundup was published December 4 and covers many releases, but the roundup alone does not establish that every listed feature was announced at Ignite. Its entries should not automatically be added to this catalogue. [4] [4]

**Field convention:** “Not stated” means not established in the cited announcement, not that a restriction or prerequisite does not exist. Dates below are source-publication dates unless explicitly identified as availability dates. All catalogue sources are Microsoft pages; the principal uncertainty is whether individual capabilities were already covered by another excluded source or were previously released.

## Product announcement catalogue

### Azure resilience and backup

The following are directly described in an Ignite-day product-team post. Their overlap with every excluded page has **not** been fully verified. All three are for Azure application, infrastructure, business-continuity and platform teams; the post does not specify a license prerequisite or geographic availability. [1] [1]

| Product family / product | Capability and short description | Status and availability | Official source |
|---|---|---|---|
| Azure / Infrastructure Resiliency Manager | **Zonal resilience:** discover application dependencies, define resilience goals, identify gaps and validate readiness across availability zones. | **GA at Ignite**, November 17; regions **not stated**. | Microsoft Tech Community, November 17, 2026 [1] |
| Azure / Infrastructure Resiliency Manager | **Regional resilience:** define recovery objectives and assess, drill and orchestrate recovery across regions; initial scope covers **15 services**. | **Gated preview** announced at Ignite; signup required; regions **not stated**. | Same November 17 product-team post. [1] |
| Azure / Backup | **Region of choice:** choose a secondary region for backup data rather than relying only on predefined regional pairs. The post also discusses future mobility of existing recovery points. | **Preview** at Ignite; preview type and supported regions **not stated**. Do not assume recovery-point mobility has the same status. | Same November 17 product-team post. [1] [1] |

### Azure governance and hybrid management

These candidates are drawn from Microsoft’s November 24 Ignite governance recap and its Ignite-day Azure Arc roundup. The former also summarizes existing investments, so a separate check of the original release history is needed before treating every row as a newly announced Ignite launch. Audience is Azure platform, governance and security administrators unless otherwise noted. [2] [2] [3]

| Product family / product | Capability and short description | Status, availability and prerequisites | Official source |
|---|---|---|---|
| Azure / Azure Policy | **Enrollments:** a staged path from policy evaluation to enforcement. | **Public preview** in the November 24 recap; precise launch date, regions and licensing **not stated**. | Microsoft Tech Community, November 24, 2026. [2] |
| Azure / Azure Policy | **IP filtering:** policy expressions can block requests from disallowed IP addresses or CIDR ranges. | **Public preview** in the recap; precise launch date, regions and licensing **not stated**. | Microsoft Tech Community, November 24, 2026. [2] |
| Azure / Service Groups | **Group management:** group subscriptions, resource groups and resources across hierarchy boundaries; a resource can belong to multiple groups. | **GA** in the November 24 recap; exact GA date, regions and license prerequisites **not stated**. | Microsoft Tech Community, November 24, 2026. [2] |
| Azure / Arc multicloud connector | **Kubernetes onboarding:** bring Google Kubernetes Engine and Amazon EKS clusters into the Arc inventory and management experience. Audience: multicloud Kubernetes platform teams. | **Public preview** in Microsoft’s Ignite roundup; precise availability date, regions and license prerequisites **not stated**. Confirm it is not covered in an excluded Arc page before treating it as incremental. | Microsoft Tech Community, November 17, 2026. [3] |

**Do not add Azure Baseline Security Mode as a new, uncovered announcement without qualification.** The user-excluded Microsoft 365 baseline post already describes Azure’s seven Storage and Key Vault settings as a private preview. The November 24 Azure governance recap calls Azure BSM a public preview; those statements need reconciliation as to scope and timing rather than being counted as two unrelated products. [14] [2]

### Leads requiring further attribution

- **Aspire 17:** Microsoft published its release post on November 17, including Git-backed team configuration sources; an independent Ignite index classifies it as a day-one announcement. The Microsoft excerpt reviewed does not itself establish the event link. Treat it as a lead, not a verified incremental Ignite record. Source: Aspire Blog, November 17. [11] [12]
- **Planner unified plans:** Microsoft’s November 18 post describes a shared task-and-plan platform and notes that premium features depend on the assigned Copilot, Planner Plan 1, or Planner and Project Plan 3 license. The independent index associates it with Ignite, but the Microsoft post excerpt does not itself establish that link, and overlap with excluded pages remains unchecked. Source: Planner Blog, November 18. [13] [13] [11]

## Post-Ignite status changes

### Copilot Code: December rollout, not a verified December 29 announcement

Microsoft’s Copilot Code FAQ, last updated December 14 in the retrieved page, says work users need an **eligible Microsoft 365 Copilot license** and an enabled **Copilot Credits spending policy** that includes Code. It says Code is not currently available to Microsoft 365 Education or GCC tenants; local execution has separate policy and device requirements. This page does not itself state a new December 29 GA announcement. [7] [7]

**Not independently verified on an official Microsoft or GitHub page:** the third-party Message Center archive for MC1587361 reproduces a notice dated **December 10** describing Code as reaching GA beyond Frontier: phased Standard Release from **mid-December 2026**, Deferred Release from **mid-January 2027**, with availability expanding progressively. The notice links to Microsoft’s tenant-admin Message Center; tenant administrators should confirm the original there. It is a December development, not a demonstrated change **since December 28**. [10] [10]

### Foundry hosted agents on your own AKS

Microsoft’s Ignite follow-up states that the customer-owned AKS option entered **public preview on December 4, 2026**. It is not GA. Foundry manages and invokes the agents while customers operate the cluster. The preview requires **AKS Standard**, Kubernetes **1.31 or later**, supported Azure CNI networking, workload identity and a dedicated Azure Linux Kata-isolated node pool; the cited prerequisite page does not establish a separate license SKU. Verify supported regions and current terms before deployment. Sources: Microsoft’s updated Ignite post, originally November 18, and Microsoft Learn prerequisites, updated December 3. Both the original announcement and launch post were among the requested exclusions, so this appears **only as a status follow-up**. [9] [6]

### Government-cloud rollout

Microsoft Learn reports that **32-vCPU Windows 365 Cloud PCs** became generally available in **FedRAMP, GCC and GCC High** in the week of December 14, with 512 GB, 1 TB and 2 TB storage options. This is a December government-cloud expansion; the cited Learn entry does not independently identify a post–December 28 change. Source: Windows 365 Enterprise What’s New, updated December 22. [5]

Microsoft’s December 21 public-sector post separately says GPT-6.2 Sol was rolling out in **Cowork for GCC**, hosted in Azure Government. That is a government-cloud follow-up to Cowork, not evidence that all commercial Cowork features reached GCC or GCC High. Source: Microsoft Public Sector Blog. [8]

## Synthesis

**Prioritize by maturity and control boundary.** Zonal resilience and Service Groups are described as GA, whereas regional recovery, policy enrollment and Arc Kubernetes onboarding remain previews; use separate production-adoption criteria for each. Regional resilience also requires a deliberate recovery-region and data-residency decision rather than assuming zone-level protection covers a region-wide outage. [1] [1] [2]

**Prioritize by tenant and license.** Copilot Code’s spending policy and tenant eligibility, Foundry’s cluster requirements, and government-cloud availability are independent constraints. A GA or rollout label does not mean every tenant has access. [7] [6] [5]

**Remaining gaps:** This partial pass did not establish a complete incremental catalogue for Security Copilot, Power Automate, Power Pages, Exchange Online, Visual Studio, .NET, Teams, Viva, Fabric, Azure Monitor, Azure Container Apps, Purview, Intune, Defender, Entra, licensing or all named industry verticals. Nor did it fully reconcile the 143 exclusion pages, every roadmap and Message Center record, or all late-December Learn updates. Before using the table as an exhaustive inventory, compare each capability—not just its source URL—against those pages and check dated official status and regional availability. The lack of a row for a product is **not** evidence that Microsoft made no announcement.

## References

1. *Beyond availability zones - Building resilience across regions with Azure | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/reliability-and-resiliency-in-azure/beyond-availability-zones---building-resilience-across-regions-with-azure/4573795
2. *Azure Governance & Management @ Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/azure-governance--management--microsoft-ignite-2026/4571751
3. *Govern, Secure, and Operate Anywhere with Azure Arc | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurearcblog/govern-secure-and-operate-anywhere-with-azure-arc/4573259
4. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
5. *What's new in Windows 365 Enterprise | Microsoft Learn*. https://learn.microsoft.com/en-us/windows-365/enterprise/whats-new
6. *Prerequisites and AKS requirements (preview) - Microsoft Foundry | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/hosted-agent-own-aks-prerequisites
7. *Copilot Code common questions | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/code-faq
8. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
9. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
10. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
11. *All announcements · Ignite 2026*. https://ignite2026.recapped.fi/all
12. *Aspire 17 is ready for primetime | Aspire Blog*. https://devblogs.microsoft.com/aspire/whats-new-aspire-17/
13. *Introducing unified tasks and plans for Copilot and Microsoft 365 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/PlannerBlog/introducing-unified-tasks-and-plans-for-copilot-and-microsoft-365/4573958
14. *Ignite’26 Spotlight: Announcing Microsoft Baseline security mode 2026 General Availability | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/ignite%E2%80%9926-spotlight-announcing-microsoft-baseline-security-mode-2026-general-ava/4572694
