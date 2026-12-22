# Microsoft Ignite 2026: Additional Announcement Catalogue

## Executive Summary

- **This is a partial catalogue, not a verified exhaustive inventory.** The product-team posts below are not themselves in the supplied exclusion list, but a complete feature-by-feature comparison against all 131 excluded pages remains outstanding.
- **Healthcare integration:** Logic Apps’ HL7 connector was generally available across production regions by 17 November; its MLLP connector was in public preview for hybrid Standard workflows. [2] [2] [2]
- **Other integration updates:** Microsoft also described an MSMQ connector and a per-Logic-App monitoring dashboard in public preview. [1] [1] [1]
- **Foundry browser automation:** At Ignite, Microsoft described bring-your-own proxy, CAPTCHA management and secret management as preview features; profile reuse was preview and coming soon. [3] [3] [3] [3] [3]
- **Copilot Code:** I did not find a Microsoft blog or Learn announcement of GA published after 21 December. A third-party mirror of a 10 December Message Center notice says GA was rolling out; that is **not independently verified here on a Microsoft page**. [6] [7]
- **Hosted agents on customer AKS:** Microsoft’s existing update says public preview began on **4 December**, not GA. It predates the requested post-21-December change window. [8]

## Catalogue of Additional Announcements

**Reading the table:** “By” dates are the publication dates on which the stated status was reported, not necessarily the original launch date. “Not stated” means the cited post does not establish the requested detail; it does not mean there is no requirement or regional restriction. The audience descriptions identify the apparent intended users, rather than a verified eligibility list.

| Product family / product | Capability and short description | Status; date and regions | Audience and prerequisites | Official source |
|---|---|---|---|---|
| Azure integration / **Logic Apps Standard** | **HL7 connector:** encodes and decodes HL7 messages for clinical-system integration. | **GA by 17 November 2026**; all production regions. | Healthcare integration teams. Requires Logic Apps Standard; HL7 schemas need an integration account in the same subscription and region. A separate licence or price is not stated in the cited post. | HL7 and MLLP announcement, **17 November 2026**. [2] [2] [2] |
| Azure integration / **Logic Apps Standard** | **MLLP connector:** receives and sends HL7 messages over the healthcare transport protocol. | **Public preview by 17 November 2026**; regions not stated. | Healthcare integration teams; requires Standard workflows using the **hybrid deployment option**. Separate licence and price not stated. | HL7 and MLLP announcement, **17 November 2026**. [2] [2] [2] |
| Azure integration / **Logic Apps** | **MSMQ connector:** extends connectivity to legacy applications. | **Public preview by 17 November 2026**; regions not stated. | Enterprise integration developers; licensing and deployment prerequisites not stated. | Logic Apps Ignite roundup, **17 November 2026**. [1] [1] |
| Azure integration / **Logic Apps** | **Unified dashboard:** consolidates workflow execution monitoring and troubleshooting for individual logic apps. | **Public preview by 17 November 2026**; regions not stated. | Integration operations teams; licensing and deployment prerequisites not stated. | Logic Apps Ignite roundup, **17 November 2026**. [1] [1] |
| Microsoft Foundry / **Browser Automation tool** | **Bring-your-own browser proxy:** routes cloud-browser traffic through an organization’s proxy infrastructure, with configurable routing. | **Preview by 18 November 2026**; regions not stated. | Agent developers and enterprise network administrators. Requires the Foundry Agent Service browser tool; proxy credential handling uses Azure Key Vault and managed identities. Separate licensing and pricing not stated. | Browser Automation Ignite announcement, **18 November 2026**. [3] [3] [3] [3] [3] |
| Microsoft Foundry / **Browser Automation tool** | **CAPTCHA management through Web Bot Auth.** | **Preview by 18 November 2026**; regions not stated. | Developers building browser-automation agents; other prerequisites, licensing and pricing not stated. | Browser Automation Ignite announcement, **18 November 2026**. [3] [3] [3] |
| Microsoft Foundry / **Browser Automation tool** | **Secure sign-in:** secret management and reusable browser profiles. | Secret management: **preview by 18 November 2026**. Profile reuse: **preview, coming soon**; no date or regions stated. | Developers building browser-automation agents; other prerequisites, licensing and pricing not stated. | Browser Automation Ignite announcement, **18 November 2026**. [3] [3] [3] |

The Foundry post also calls the underlying Browser Automation tool GA and describes private-network access in preview. Those broader capabilities are not counted as separate new items here: overlap with excluded Foundry sources has not been resolved. [3] [3]

## Availability Changes Since 21 December

**No qualifying change after 21 December was established in the available evidence.** In particular, a December target or a rollout notice dated on or before the cutoff is not evidence of a later status change.

### Copilot Code

The requested Microsoft 365 roadmap entry was reported as **Rolling out**, with a December 2026 GA date and worldwide standard multi-tenant cloud scope, in information last verified on 21 December. [7] A third-party archive reproducing Message Center notice **MC1587361**, dated 10 December, describes Copilot Code as generally available and rolling out beyond Frontier. The archived notice is **not a directly verified Microsoft blog or Learn publication**, and its date is before the requested cutoff. [6]

I did **not identify a Microsoft blog or Learn page announcing Copilot Code GA after 21 December 2026**. That is a finding from the available evidence, not proof that no such page exists.

### Foundry hosted agents on customer AKS

Microsoft’s update says hosted agents on a customer’s own AKS cluster entered **public preview on 4 December 2026**. It does not establish GA or a status change after 21 December. The existing announcement is excluded from the additional-item catalogue but is reported here because the question specifically asks about its subsequent status. [8]

### Government-cloud rollout context

Microsoft’s **21 December** government update reported personalized Work IQ responses rolling out in GCC, GCC High and DoD; Copilot Chat across Teams conversations available in those clouds; and PowerPoint Live slide explanations available there to users with a Microsoft 365 Copilot licence. These are useful regional signals, but the post is **on**, not after, the cutoff, and the available evidence does not independently link each rollout to a distinct Ignite announcement. They are therefore not counted as post-cutoff Ignite status changes. [4] [4] [4] [4]

Official source: Copilot for Government update, published **21 December 2026**.

## Coverage and Verification Limitations

The catalogue should be treated as a **set of leads with official product evidence**, not the final de-duplicated delta against every excluded page. In particular, the cited Logic Apps and Foundry posts establish the capabilities and statuses, but the remaining item-level exclusion comparison could remove entries already covered elsewhere in the supplied list.

The available evidence is insufficient to provide a reliable additional-item catalogue for **Security Copilot, Power Automate, Power Pages, Copilot Studio, Purview, Intune, Windows 365, Azure Virtual Desktop, Fabric, Azure Monitor, AKS, Container Apps, Visual Studio, .NET, Exchange Online, Viva, Defender, Entra, licensing, retail, manufacturing, or financial services**. This does not mean that those areas had no announcements. Several relevant roundups were among the expressly excluded sources; others did not establish both an Ignite connection and a distinct unexcluded capability.

The Teams October–December roundup, published **4 December 2026**, is an official follow-up inventory, but its reporting period is broader than Ignite. Its entries should not all be classified as Ignite announcements without individual corroboration. [5] [5] [5]

## Synthesis

For planning, the **HL7 GA release** is the clearest production-ready item in this partial set, while **MLLP and the Foundry browser additions** require preview-risk assessment and regional confirmation. [2] [2] [3] [3] For governance, distinguish the **21 December government-cloud update** from changes occurring after that date. [4] [4] [4] Before using the table as an exclusion-complete inventory, compare each capability against the Book of News and all supplied pages, then verify tenant eligibility, regional availability and pricing against current product documentation.

## References

1. *What's new in Azure Logic Apps at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-logic-apps-at-microsoft-ignite-2026/4574191
2. *Announcing HL7 General Availability and MLLP Connector Public Preview in Azure Logic Apps | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/announcing-hl7-general-availability-and-mllp-connector-public-preview-in-azure-l/4574174
3. *Browser Automation Tool in Microsoft Foundry : Ignite'26 Announcements | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/browser-automation-tool-ignite
4. *Copilot for Government: Model Update, Personalized Responses, Stronger Meetings, Clearer Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/copilot-for-government-model-update-personalized-responses-stronger-meetings-cle/4584205
5. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
6. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
7. *RM571887 - Microsoft Copilot (Microsoft 365): Copilot Code | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/RM571887?from=1&to=2
8. *Hosted agents in Foundry Agent Service at Ignite 2026: from pilot to production inside your enterprise boundaries | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/hosted-agents-foundry-agent-service-ignite-2026
