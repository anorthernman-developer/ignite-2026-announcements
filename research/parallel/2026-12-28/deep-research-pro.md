# Microsoft Ignite 2026: Additional Announcements and Status Changes

## Executive Summary

- **Two candidate additions**: Azure Database for MySQL Premium SSD v2 and Azure Compute Spot plus have product-team announcements outside the supplied URL list. The comparison against all 138 exclusions is incomplete, so these are **candidates, not a verified exhaustive catalogue**. [1] [2]
- **MySQL storage**: Premium SSD v2 was announced in **public preview**, with independently configurable capacity, IOPS and throughput. Microsoft identifies supported V6 compute families; regional availability requires checking. [1] [1] [1]
- **Spot plus**: The public preview targets longer best-effort runtimes and earlier eviction signals for interruptible Azure workloads. Microsoft’s page displays **two different publication dates**, which matters for the event-date filter. [2] [2] [2]
- **Copilot Code**: An independent archive reproduces a December 10 Message Center notice describing a phased GA rollout from mid-December. This is **not a newly verified change since December 24**; Microsoft Learn says rollout is gradual. [3] [3] [3] [4]
- **Foundry on customer AKS**: Microsoft says public preview began **December 4**, before the requested status-change baseline. It should not be reported as a new post-December 24 change. [9]
- **No confirmed post-baseline transition**: The evidence reviewed does not establish a dated official GA or preview transition during **December 25–28**. Absence of a finding is not proof that none occurred. [4] [8]

## Security, identity and compliance

**No additional Security Copilot, Defender, Entra, Purview or Intune announcement is included in the candidate catalogue.** The supplied exclusions already cover major product-team and security roundups. An additional security item would need both an official Ignite announcement and an item-level check against those pages; neither a new URL nor a December roundup alone establishes novelty.

The same distinction matters for government-cloud rollout dates. The supplied exclusions already include the Ignite government and Copilot security coverage, so repeating their GCC or GCC High plans as new discoveries would risk duplicating the requested exclusions. This is a coverage limitation, not a finding that there were no relevant launches.

## Workplace, automation and industry

**The follow-up material reviewed did not establish another non-duplicate catalogue entry.** Microsoft’s December 16 Teams developer recap describes interactive HTML widgets, but explicitly directs readers to the Ignite feature-release post already on the exclusion list. It should not be counted again merely because the recap is a different publication. [10] [10] [10]

The December manufacturing follow-up discusses customer applications and lessons from Ignite rather than establishing a separately dated new product release. The industrial IoT product post contains technical detail, but its central IoT Hub, IoT Operations and Device Registry announcements overlap the excluded Azure sovereign-and-industrial roundup. They are therefore not added here. [11] [11] [6] [6] [7]

No additional official, non-duplicate Ignite announcement was established in this pass for **Power Automate, Power Pages, Copilot Studio, Exchange Online, Viva, retail, financial services, public sector, or healthcare beyond Dragon Copilot**. Monthly updates were not treated as Ignite announcements without an explicit connection to the event.

## Azure, data and developer tools

**The following are the strongest candidate additions, subject to the incomplete exclusion check.** “Not stated” means the cited announcement did not establish the field; it does not mean that a requirement or regional limitation does not exist.

| Product family / product | Capability and description | Status, date and regions | Audience and prerequisites | Official announcement |
|---|---|---|---|---|
| Azure data / **Azure Database for MySQL** | **Premium SSD v2 managed disks**: independently configure disk capacity, IOPS and throughput for MySQL workloads. | **Public preview**, announced **November 17, 2026**. Regions are not enumerated in the announcement. | MySQL database administrators and application operators. Microsoft identifies the General Purpose and Memory Optimized **V6** families. Disk charges are hourly for provisioned capacity and performance beyond included baselines; the post states **3,000 IOPS** and **125 MiB/s** included. A separate license requirement is not stated. | Microsoft Azure Database for MySQL Blog, November 17, 2026. [1] [1] [1] [1] [1] |
| Azure compute / **Azure Virtual Machines** | **Spot plus**: interruptible VMs with a best-effort **60-minute** runtime target, earlier eviction notice and no VM usage charge if Azure reclaims capacity within the first hour. | **Public preview**; regions not stated. The page header says **November 17, 2026**, but its footer says **published November 13**. An independent Ignite recap identifies it as an Ignite announcement; the date conflict remains unresolved. | Batch, CI, rendering and other interruption-tolerant workloads. An Azure subscription must register the preview feature and providers; API version **2026-04-01 or later** is specified. It costs more than standard Spot and less than pay-as-you-go; exact regional prices and any separate license requirements are not stated. | Microsoft Azure Compute Blog, header dated November 17, 2026; footer reports November 13. [2] [2] [2] [2] [2] [2] [12] |

The MySQL announcement distinguishes provisioned capacity from performance charges; its benchmark claims should not be assumed to predict a particular customer workload. Spot plus remains evictable and its runtime target is **best effort**, not a guarantee. Neither row should be treated as a confirmed post-December 24 status change. [1] [2] [2]

No additional non-duplicate announcement was established here for **Azure Monitor, AKS, Azure Container Apps, Azure Virtual Desktop, Windows 365, Fabric, Visual Studio or .NET**. In several of those areas the relevant roundups or feature announcements are already among the excluded pages.

## Post-24 December status changes

**No change dated December 25–28 was verified in the available evidence.** In particular, a December GA target, a current-looking page, or a publication updated before December 25 does not by itself prove a transition after the baseline.

### Copilot Code: earlier rollout evidence, not a new change

Microsoft’s Copilot Code overview, shown as updated **December 15, 2026**, says Code is rolling out gradually; it does **not** explicitly announce a post-December 24 GA event. Microsoft’s older product-team post is dated October 21, not after the baseline. [4] [4] [5]

Separately, the **independent** Message Center archive for MC1587361 reproduces a notice dated **December 10**: Standard Release was to roll out in phases from mid-December, with Deferred Release beginning mid-January 2027. It identifies users with a Microsoft 365 Copilot license enabled through an applicable spending policy. The corresponding official Message Center item requires administrator access; the archived text was **not independently verified in the official tenant-facing message**. It is useful corroboration of the earlier rollout, not proof of a new announcement after December 24. [3] [3] [3] [3] [3]

### Foundry hosted agents on AKS

Microsoft’s Ignite post was updated to say that hosted agents on a customer’s own AKS cluster entered **public preview on December 4**. The cited prerequisites include AKS Standard, a dedicated Kata node pool, and the same subscription and region as the Foundry account. This is an earlier status update, not a post-December 24 transition or a claim of GA. [9] [9] [9]

## Synthesis

The MySQL and Spot plus candidates differ on **workload**, **commercial model**, and **evidence certainty**: MySQL gives database operators tunable disk performance; Spot plus trades eviction risk for a lower-than-pay-as-you-go compute price; and Spot plus has an unresolved publication-date conflict. Evaluate regional support, preview terms and actual workload economics before deployment. [1] [1] [2] [2]

This is a **partial result**. A complete catalogue requires an item-by-item comparison with all supplied exclusions, further official product-area and government-cloud checks, and a fresh verification of changes after December 24. In particular, do not infer that an excluded feature became GA merely because a later roundup mentions it, or that a feature absent from this report had no Ignite announcement.

## References

1. *Announcing Premium SSD v2 for Azure Database for MySQL - Public Preview at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/adformysql/announcing-premium-ssd-v2-for-azure-database-for-mysql---public-preview-at-ignit/4567119
2. *Public Preview: Azure Compute -Spot plus | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurecompute/public-preview-azure-compute--spot-plus/4573059
3. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
4. *Copilot Code overview | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/overview
5. *Copilot Code: Make the power of coding accessible to everyone | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/copilot-code-make-the-power-of-coding-accessible-to-everyone/4562358
6. *Put Your Industrial Data to Work with New Azure Capabilities | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/IoTBlog/put-your-industrial-data-to-work-with-new-azure-capabilities/4572221
7. *Deploy AI on your terms with capabilities announced at Ignite*. https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026
8. *RM571887 - Microsoft Copilot (Microsoft 365): Copilot Code | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/RM571887?from=1&to=2
9. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
10. *Ignite 2026 recap: building AI agents that work with your team - Microsoft 365 Developer Blog*. https://devblogs.microsoft.com/microsoft365dev/ignite-2026-recap-building-ai-agents-that-work-with-your-team
11. *Top 5 manufacturing insights at Microsoft Ignite 2026: From data to decisions | The Microsoft Cloud Blog*. https://www.microsoft.com/en-us/microsoft-cloud/blog/manufacturing/2026/12/15/top-5-manufacturing-insights-at-microsoft-ignite-2026-from-data-to-decisions
12. *Azure Updates December 2026: Ignite News and 2027 Deadlines*. https://www.zeemtechsolution.com/blog/azure-updates-december-2026
