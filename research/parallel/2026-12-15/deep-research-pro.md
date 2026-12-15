# Microsoft Ignite 2026: Additional Announcements and Status

## Executive Summary

- **Partial catalogue**: The entries below have additional Microsoft product-team sources outside the supplied exclusion list. This is **not an exhaustive inventory**; several requested areas remain unresolved. [3] [1] [2]
- **Intune**: A product-team guide describes a public-preview software compliance policy and preview agent containment controls for managed devices. Coverage depends on supported applications and agents. [3] [3] [3]
- **Viva Engage**: Enhanced Copilot began a worldwide rollout in mid-November, with completion expected by mid-December; it requires a Microsoft 365 Copilot license. The forecast is not proof that the rollout has completed. [1]
- **Windows 365 and Azure Virtual Desktop**: Direct Stream was introduced at Ignite as the name for Microsoft’s streaming investment; some technology already powers Cloud PCs, while GPU enhancements are upcoming. [2]
- **Teams**: The December quarterly roundup describes Agentic Users and says listed features are generally available unless otherwise noted. It does not establish tenant-by-tenant availability. [8] [8]
- **Copilot Code**: I did **not verify a public official Microsoft page published or updated after 14 December that explicitly confirms GA**. A third-party archive of a 10 December Message Center notice reports a phased GA rollout beginning in mid-December. Treat that as a reported schedule, not verified completion. [5] [5] [9]
- **Post-14 December changes**: No qualifying status change was established by the evidence reviewed. A December-dated guide or a planned December date alone is not proof of a change after 14 December. [9] [6]

## Scope and verification

The requested test is whether an announcement has a usable source **other than** one of the supplied excluded pages. An item can therefore also appear in an excluded source; it is included here only when an additional source supports it. Related descriptions have been consolidated by capability. Dates are source publication dates unless explicitly described as rollout dates.

**Important limitation:** the available evidence does not support a complete, de-duplicated catalogue across all requested families. The table is a verified starting point, not evidence that other announcements do not exist. “Not stated” means not established in the cited source; it does not mean no restriction exists. Where a status comes from a roundup, it is the source’s statement at publication, not a newly observed change on 15 December.

## Security, identity and compliance

Microsoft’s Intune guide connects the controls below to its Ignite roundup and provides implementation details. It also cautions that agent coverage depends on the host application, platform and signals. [3] [3]

| Family / product | Capability and description | Status; availability and regions | Audience and licensing | Official source and publication |
|---|---|---|---|---|
| Security / Intune | **Software compliance for unwanted agent host apps**: mark a device noncompliant when specified supported software is installed; Conditional Access can then restrict access to protected resources. Extensions, npm packages and standalone executables cannot be selected in this preview. | **Public preview**; available by the guide’s publication on **17 Nov 2026**. Regions not stated. | Intune and security administrators; managed Windows devices and configured Conditional Access. Specific license prerequisites not stated. | Intune local AI agent governance guide, **17 Nov 2026**. [3] |
| Security / Intune and Windows | **Agent containment policy for Microsoft Execution Containers (MXC)**: IT sets maximum folder and network permissions for supported agents; Windows enforces the execution boundary. Initial coverage includes GitHub Copilot CLI and OpenAI Codex CLI. | **Policy preview**; MXC itself is **GA on Windows 11**. Guide published **17 Nov 2026**; regions not stated. | IT administrators and developers; managed Windows devices and MXC-enabled agents. Specific license prerequisites not stated. | Intune local AI agent governance guide, **17 Nov 2026**. [3] [3] |

The guide also describes Defender AI agent runtime protection and names its eligible licenses and device prerequisites. It does not, by itself, establish a **post-14 December** status transition, so that transition is not claimed here. [3]

No additional, sufficiently verified Ignite-specific Security Copilot, Entra or Purview announcement was established for this partial catalogue. In particular, existing Security Copilot documentation must not be assumed to describe a 2026 Ignite announcement merely because it mentions agents. [3]

## Microsoft 365, Teams and workplace

| Family / product | Capability and description | Status; availability and regions | Audience and licensing | Official source and publication |
|---|---|---|---|---|
| Viva / Microsoft Copilot in Viva Engage | **Enhanced Copilot in Engage** analyzes and synthesizes community conversations, creates reports and presentations, uses Work IQ context, and brings agents and Cowork into the pane. | **Rolling out**, not labeled GA in the cited post. Global rollout began **mid-Nov 2026**, with completion **expected mid-Dec 2026**. | Employees, community managers, leaders and communicators; **Microsoft 365 Copilot license** required. On by default for existing users; agent billing follows Microsoft Copilot. | Enhanced Microsoft Copilot in Viva Engage, **18 Nov 2026**, updated 23 Nov. [1] [1] |
| Collaboration / Microsoft Teams | **Agentic Users** give agents their own Entra-backed identities and permissions to participate in chats, channels and meetings under administrative oversight. | The quarterly roundup says its features are **GA unless otherwise noted**, with no exception shown for this entry. Published **4 Dec 2026**; regions and exact rollout date not stated. | Teams users, agent builders and IT administrators. Specific licenses not stated. | What’s new in Microsoft Teams, October–December 2026, **4 Dec 2026**. [8] [8] |
| Cloud desktops / Windows 365 and Azure Virtual Desktop | **Direct Stream** groups streaming capabilities including multipath, fast reconnect, TURN relays and graphics encoding. Upcoming GPU improvements are intended for graphics-intensive workloads. | Existing streaming technology is **already in use**; GPU improvements are **coming soon**. Introduced at Ignite; the recap is dated **4 Dec 2026**. Regions not stated. | Cloud PC and remote desktop users and administrators; specific license prerequisites not stated. Microsoft says the naming change does not change existing pricing or deployments. | Windows 365 November recap, **4 Dec 2026**. [2] |

The Teams article covers an entire quarter, not just Ignite. Its other entries should not automatically be classified as Ignite announcements. The Windows roundup likewise reports that admin alerting is GA in **GCC and GCC High**, but it does not establish that rollout as an Ignite 2026 announcement, so it is not added as a separate catalogue item. [8] [2]

No eligible Exchange Online Ignite-specific follow-up was established in the evidence reviewed. That is an evidence gap, not a finding that Exchange had no announcements.

## Power Platform, business applications and industries

No Power Automate, Power Pages or Copilot Studio item is included as verified here: the available evidence does not establish both the required Ignite linkage and a qualifying non-excluded official source with the requested details. The same limitation applies to retail, financial services, public sector, manufacturing and healthcare beyond Dragon Copilot. A monthly update or government-cloud release should not be attributed to Ignite without an event-specific link.

## Azure, developer tools and data

| Family / product | Capability and description | Status; availability and regions | Audience and licensing | Official source and publication |
|---|---|---|---|---|
| AI / Microsoft Foundry, Microsoft-Decision-1.1 | **Decision model update** adds image input alongside text. The .NET tutorial demonstrates routing support requests through an agent using the model. | **GA in Foundry** as stated on **1 Dec 2026**; the tutorial does not establish a new post-14 December change. Regions and exact GA date not stated. | Developers building decision-enabled applications; a deployed model is used in the sample. Pricing and licensing prerequisites not stated. | .NET decision-agent tutorial, **1 Dec 2026**. [4] [4] |

The tutorial explicitly says the model was announced at Ignite; it is not itself a Visual Studio or .NET product release. [4] No additional verified Ignite-specific Visual Studio, Fabric, Azure Monitor, AKS or Azure Container Apps item is established in this partial catalogue. In particular, **Foundry hosted agents on a customer’s own AKS must not be described as GA** without a qualifying confirmation of that change.

## Copilot Code and changes since 14 December

**Answer to the specific GA question: not confirmed on the public official pages reviewed.** Microsoft’s Use Copilot Code guide was updated **15 December 2026**, but its description of how to use Code does not itself say Code became generally available. The official Code FAQ is titled “Frontier” and says availability is rolling out and depends on plan and organizational enablement. These documents do not conclusively prove that GA has not happened; they do not explicitly confirm it. [9] [6] [6]

**Unverified on a public official page:** The third-party Message Center archive for MC1587361, published **10 December**, reproduces a notice saying GA is being reached, with standard-release rollout beginning **mid-December 2026** and deferred release beginning **mid-January 2027**. It says affected users need a Microsoft 365 Copilot license and an applicable spending policy. The archive is not an official public Microsoft page; the reported schedule was issued before the requested cutoff and is not evidence that rollout had started or completed by 15 December. Administrators can check the underlying notice in their own Message Center. [5] [5] [5] [5]

## Synthesis

For deployment, distinguish **technical status** from **actual tenant availability**, and distinguish an anticipated date from a completed rollout. Intune’s two controls are previews; pilot them against supported agents and Conditional Access before broad deployment. Viva Engage has a global rollout forecast and a stated license prerequisite, but completion still needs confirmation. The Teams roundup’s general GA convention is useful, though tenant, region and licensing details need separate validation. [3] [3] [1] [8]

For procurement and reporting, do not record Copilot Code or hosted agents on customer AKS as a newly confirmed post-14 December GA on the evidence presented here. Recheck the official roadmap, tenant Message Center and release documentation before making commitments. The missing product families and the lack of a complete independent inventory mean this report should not be used as a comprehensive audit of Ignite announcements. [5] [6]

## References

1. *Introducing the enhanced Microsoft Copilot in Viva Engage | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_engage_blog/introducing-the-enhanced-microsoft-copilot-in-viva-engage/4574225
2. *What’s new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779
3. *A guide to governing local AI agents with Intune | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/intunecustomersuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284
4. *Build a .NET decision agent with Microsoft Agent Framework and Foundry - .NET Blog*. https://devblogs.microsoft.com/dotnet/build-a-decisionpowered-dotnet-agent-with-microsoft-agent-framework-and-microsoft-foundry
5. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
6. *Copilot Code common questions (Frontier) | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/code-faq
7. *From conversations to intelligence: What's new for Viva Engage at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_engage_blog/from-conversations-to-intelligence-whats-new-for-viva-engage-at-microsoft-ignite/4572999
8. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650
9. *Use Copilot Code | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/use-code
