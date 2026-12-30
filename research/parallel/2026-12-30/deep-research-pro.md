# Microsoft Ignite 2026: Uncovered Announcements and Availability Follow-ups

## Executive Summary

- **Completeness**: This is a **partial, provisional catalogue**, not an exhaustive list of announcements outside the 146 excluded pages. The remaining issue is capability-level comparison with those pages, not merely finding a different URL.
- **Post–29 December changes**: I did not find a verifiable Microsoft announcement dated **30 December** that changes an Ignite feature’s status. That is a finding from the sources checked, not proof that none exists.
- **Copilot Code**: Microsoft Learn says Code is rolling out gradually, but the accessible official page does **not explicitly call it GA**. A third-party archive reproduces a 10 December Message Center notice describing a phased GA rollout; that claim should be checked in the tenant’s Message Center. [3] [8]
- **Foundry on customer AKS**: Microsoft confirms public preview began **4 December**, earlier than the requested post–29 December change window. It should not be described as December GA. [7]
- **Government rollout**: Work IQ memory was among the Ignite Work IQ releases, and Microsoft reported it rolling out to **GCC, GCC High and DoD** on 21 December. The government update does not establish a new change after 29 December. [11] [2]
- **Promising Azure lead**: A separate Microsoft post announced on-demand SRE Agent debugging in Azure Container Apps at Ignite, in preview. It remains **provisional** because overlap with the excluded Container Apps and SRE Agent roundups has not been fully resolved. [1] [1]
- **Monthly roundups need care**: The Teams October–December roundup and the Azure Virtual Desktop host-pool expansion contain official product news, but their publication during the period does not itself establish an Ignite announcement. They are not counted as confirmed new Ignite items here. [5] [6]

## Status Changes After 29 December

**No change dated 30 December was verified in the material reviewed.** The earlier December developments below are included because the request specifically asks for December availability and government-cloud follow-ups. They are not new changes since 29 December.

| Product and capability | Evidence and status | Date, region, audience and prerequisites |
|---|---|---|
| **Microsoft Copilot — Copilot Code** | **Officially verified:** gradual rollout; the overview does not itself label the work-account rollout GA. **Not independently verified on an accessible Microsoft page:** a third-party archive of Message Center post MC1587361 says it is reaching GA beyond Frontier. | Microsoft Learn overview, updated **15 December 2026**: official page. Work users need an eligible Microsoft 365 Copilot license and an enabled Copilot Credits spending policy including Code. Microsoft says Code is not currently available to Education or GCC tenants. The archived notice says Standard Release begins mid-December and Deferred Release mid-January 2027; it does not establish completion. [3] [3] [4] [8] |
| **Microsoft Foundry — hosted agents on your own AKS** | **Public preview**, not GA. Agents run on a customer-operated AKS cluster. | **4 December 2026**, per Microsoft’s update. The Ignite post specifies an AKS Standard cluster with a dedicated Kata node pool, in the Foundry account’s subscription and region. Audience: agent developers and AKS platform teams. License and eligible region list were not verified here. [7] [7] [7] |
| **Microsoft 365 Copilot / Work IQ — personalization memory** | **Rolling out**, rather than a confirmed completed government-wide deployment. Microsoft says Copilot can remember a user’s preferences and draw on chat history. | Microsoft’s government update, published **21 December 2026**, reports rollout to **GCC, GCC High and DoD**. Audience: government Copilot users and administrators. The update does not state the complete licensing prerequisites. [2] [2] [2] |

For Code, the **unverified third-party reproduction** is MC1587361, dated **10 December 2026**. It links to the official tenant-admin Message Center. It reports a phased rollout and says not every eligible tenant receives access immediately; neither a roadmap status of “Rolling out” nor access to a particular tenant proves rollout completion. [8] [8] [8]

The Foundry preview confirmation is in the Microsoft Ignite hosted-agent post, published **18 November 2026** and subsequently updated. Its December 4 date precedes the already-verified 29 December baseline, so it is contextual confirmation, not a newly discovered post-baseline transition. [7] [7]

## Security, Identity and Management

**No additional security or identity capability can be confidently added to the de-duplicated catalogue from the reviewed evidence.** In particular, the Security Copilot and Purview searches surfaced material overlapping the explicitly excluded security and product-family roundups. A new article URL alone would not make an already-described capability eligible.

One **unresolved Intune lead** is worth checking against the excluded Intune Ignite and December posts:

- **Product family and product:** Endpoint management; Microsoft Intune.
- **Capability:** Faster post-enrollment device management. Microsoft describes an immediate check for remaining required apps after the Enrollment Status Page or Windows Autopilot device preparation completes, on Windows and macOS. The intended audience is endpoint administrators; region, precise availability date and licensing prerequisites were not established in the passages reviewed. [9]
- **Official source:** Intune’s journey to faster device management, **18 November 2026**. An **independent** Ignite inventory characterizes the article as a day-two announcement, but the retrieved official excerpt does not itself verify that Ignite attribution or establish non-overlap. Treat it as a lead, **not a verified additional catalogue entry**. [10] [9]

## Azure Infrastructure and Development

**One Azure announcement has a direct official Ignite attribution, but its exclusion status remains unresolved.**

| Field | Provisional candidate |
|---|---|
| Product family / product | Azure infrastructure and operations / Azure Container Apps with Azure SRE Agent |
| Capability and description | **On-demand portal debugging**: start a serverless interactive session from a container app to investigate configuration, deployment, scaling or failures. The agent asks permission before reading data, uses the user’s Azure identity, and is read-only. [1] [1] |
| Status / availability | **Preview**, rolling out as of the post; the source does not specify public versus private preview, eligible regions, a precise completion date, pricing or a separate license. Do not assume any of these. [1] [1] |
| Audience | Container-app developers and operations teams troubleshooting workloads. [1] |
| Official source / publication | Azure SRE Agent brings on-demand, AI-powered operations to your ACA workloads, **17 November 2026**. [1] |
| Exclusion check | **Unresolved:** compare this specific portal experience with the excluded Azure Container Apps and SRE Agent Ignite roundups before adding it to a final catalogue. |

The official Azure Virtual Desktop regional host-pools post is a useful **adjacent, not confirmed Ignite-linked**, item. It says regional host pools were already GA in East US 2 and Central US and announces expansion to **12 additional regions**, including Australia East, Canada Central, East Asia, North Europe and West Europe. Microsoft plans to deprecate creation of new geographical host pools but gives **no date**; existing pools remain supported and require no immediate migration. The page displays **23 November** at the top and **20 November** in its publication metadata, so its exact publication date is conflicting. Licensing was not established. [6] [6] [6] [6] [6]

A separate .NET Conf notice places the official .NET 11 launch at **10–13 November**, before Ignite. A November or December Visual Studio or .NET release should therefore not be added merely because it occurred near the conference. [13] [13]

## Microsoft 365, Business Applications and Industries

**The available follow-ups do not establish a complete set of additional Ignite-only announcements across Teams, Power Platform, Exchange, Viva and industry solutions.**

The official Teams October–December roundup, published **4 December 2026**, says features are GA unless otherwise marked. Examples include consecutive interpretation in bilingual meetings, billed to the eligible organizer through Copilot Credits after a spending policy is configured, and intelligent meeting recaps without retaining a transcript. However, the roundup does not establish that each feature was **announced at Ignite**, and some Teams agent capabilities also appear in excluded sources. Neither example is counted as a verified uncovered Ignite announcement. [5] [5] [5] [5] [5]

The government post also reports that the unified Teams Copilot experience was available in **GCC, GCC High and DoD**, while Facilitator was rolling out in **GCC**, as of **21 December**. These are useful government availability updates, but the post alone does not establish that each was an Ignite announcement. The same distinction applies to its Viva Insights and Copilot Analytics update. [2] [2] [2]

A further **unverified lead** is Microsoft Planner’s unified tasks and plans post. An independent Ignite inventory describes a unified service spanning To Do and Planner, with premium features governed by the user’s license, and classifies it as GA on 18 November. The official post itself was not inspected for its publication date, precise scope, regions, prerequisites, or overlap with excluded pages. It should not yet be entered as verified. [10] [10] [10]

No additional distinct, officially verified Ignite-linked entries were established here for **Security Copilot, Power Automate, Power Pages, Exchange Online, Visual Studio, .NET, retail, financial services or healthcare beyond Dragon Copilot**. That is an evidence gap, not a claim that Microsoft made no announcements in those areas.

## Synthesis

**Use the status table for near-term decisions; use the candidate leads only after verification.** Across availability, evidence quality and scope, the distinctions are material:

1. **Availability:** Foundry-on-AKS is a December **public preview**; Code’s official overview confirms a gradual rollout but does not itself explicitly say GA; government memory is **rolling out**, not confirmed complete. [7] [3] [2]
2. **Evidence:** The Code Message Center reproduction and Planner inventory are secondary evidence. Verify the former in the tenant admin center and the latter against the actual Microsoft post before relying on their status labels. [8] [10]
3. **Exclusion and attribution:** Before publishing a final catalogue, compare each candidate capability—not just its URL—against the excluded pages, and require an explicit Ignite link or announcement. The Azure SRE Agent portal experience is the strongest official candidate in this partial review, but its overlap check is still open. [1]

Regions, exact release dates and licensing should remain **“not established”** wherever the cited source does not specify them. Do not infer worldwide GA from a blog’s publication date, a roadmap rollout, or the availability of a related parent product.

## References

1. *Azure SRE Agent brings on-demand, AI-powered operations to your ACA workloads | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/azure-sre-agent-brings-on-demand-ai-powered-operations-to-your-aca-workloads/4573380
2. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
3. *Copilot Code overview | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/overview
4. *Copilot Code common questions | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/code-faq
5. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
6. *Expanding regional host pools in Azure Virtual Desktop and the path forward*. https://techcommunity.microsoft.com/blog/AzureVirtualDesktopBlog/expanding-regional-host-pools-in-azure-virtual-desktop-and-the-path-forward/4574201
7. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
8. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
9. *Intune’s journey to faster device management*. https://techcommunity.microsoft.com/blog/microsoftintuneblog/intune%E2%80%99s-journey-to-faster-device-management/4574234
10. *All announcements · Ignite 2026*. https://ignite2026.recapped.fi/all
11. *What's new in Work IQ at Ignite 2026: agents that get work done | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/whats-new-in-work-iq-at-ignite-2026-agents-that-get-work-done/4572219
12. *What's new in Copilot Studio Microsoft Learn https://learn.microsoft.com › ... › Microsoft Copilot Studio*. https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
13. *Get Ready for .NET Conf 2026! - .NET Blog*. https://devblogs.microsoft.com/dotnet/get-ready-for-dotnet-conf-2026
