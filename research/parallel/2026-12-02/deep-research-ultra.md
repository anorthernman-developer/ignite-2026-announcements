# Ignite 2026: Additional Launches and December Availability Watch

## Executive Summary

- **Copilot Studio Adds Deployment Detail**: The November 18 product post distinguishes customer conversation harness GA, app creation rolling into GA, collaboration GA, and several developer previews -> treat these as separate capabilities rather than one undifferentiated Copilot Studio release. [7]
- **December Does Not Necessarily Mean GA**: Dedicated agent accounts are scheduled to enter **public preview in December 2026**, without an exact day -> do not classify this as a December GA commitment. [7]
- **JetBrains Receives Its Own Ignite Release**: GitHub's November 17 changelog adds four explicitly labelled previews and product-specific development, administration, and review changes -> distinguish JetBrains availability from previously covered Copilot-wide announcements. [5]
- **Logic Apps Remains A Preview Refresh**: The Ignite update adds automation capabilities and expands regional availability over approximately a couple of weeks -> do not describe the update as a service-wide GA launch or immediate worldwide availability. [14]
- **Defender Adds An Emerging-Threats Experience**: A separate November 17 security post announces a public preview for zero-day and emerging-threat discovery -> retain this experience as one capability, not separate announcements for each widget or filter. [15]
- **December 1 Includes A Commercial Change**: An official partner recap requires a new Copilot in 30 trial SKU from **December 1** -> this is a transaction requirement, not a software GA transition. [6]
- **Post-Event Publication Is Not A New Release**: The December 1 .NET article refers back to an Ignite model announcement; the November 25 Microsoft 365 recap focuses on community and adoption -> neither establishes a new December product launch. [17][13]

**Scope:** This is a partial catalogue of additional product-level announcements and rollout details, current through **December 2, 2026**. It does not re-list the headline announcements in your exclusion set. Product-specific integrations are distinguished from their underlying platform capabilities; uncertain Ignite attribution and secondary-only claims appear separately rather than being presented as confirmed launches.

In the tables, **NS** means the cited announcement does **not state** the information. It does not mean that a feature is unavailable, unlicensed, or unrestricted. Source identifiers resolve to the exact URLs and publication dates in References.

## Copilot Studio: Separate GA, Preview, And December Commitments

The November 18 Copilot Studio post is an additional product-level source outside your supplied list. Its important distinction is between capabilities available now, capabilities rolling out during November, and capabilities scheduled for a later preview. [7]

| Product family | Product | Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites | Official source / publication |
|---|---|---|---|---|---|---|---|---|---|
| Power Platform / Copilot | Copilot Studio | Customer conversation harness | Customer-facing voice and chat experiences, including contextual handoff to a live agent. | **GA** | Available at the November 18 announcement | NS | Customer-service agent builders | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio and Copilot Cowork | Apps | Makers create apps that structure work and bring relevant information and actions together. | **GA rollout** | Rolling out during **November 2026**; no exact completion day stated | NS | Makers and business-process owners | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Decision-powered workflow classification | The classify node uses a decision-scoring model by default, with email triage and routing among the examples. | **Not separately stated** | Described in the November 18 release; separate availability date NS | NS | Workflow makers | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Agent and workflow creation through Cowork and Code | Natural-language creation of agents and workflows through these experiences. | **Public preview** | Announced November 18; separate rollout date NS | NS | Business users, makers, and developers | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Dedicated agent accounts | Managed credentials and access to approved resources for agents. | **Coming soon: public preview** | **December 2026**, exact day NS | NS | Agent administrators and builders | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Agent sharing | Multiple makers collaborate on the same agent in Copilot Studio. | **GA** | Available at the November 18 announcement | NS | Agent-making teams | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Command-line tools | Command-line tooling for agent developers. | **Public preview** | Announced November 18; separate rollout date NS | NS | Developers | NS | S1, Nov. 18, 2026 [7] |
| Power Platform / Copilot | Copilot Studio | Copilot Studio MCP | MCP capability for developer integration with Copilot Studio. | **Public preview** | Announced November 18; separate rollout date NS | NS | Developers and tool integrators | NS | S1, Nov. 18, 2026 [7] |

The deployment distinction matters: the source does not give a blanket GA status, regional matrix, or licensing entitlement for this collection. Dedicated accounts remain a **scheduled December preview**, whereas sharing and the customer conversation harness have stronger availability statements.

**Case study - customer conversation harness:** The separate October 21 post describes the harness as a public preview. The November 18 Ignite post calls it generally available. This supports an **Ignite-time preview-to-GA transition**, not a transition occurring after December 1. [18][7]

For implementation planning, use the November GA statement for the harness, but retain the more limited status of the CLI, MCP, and account capabilities. Combining them into a single "Copilot Studio is GA" entry would conceal materially different deployment commitments.

## GitHub Copilot In JetBrains: Four Previews And An IDE Retirement

GitHub published a dedicated **November 17, 2026** JetBrains Ignite changelog outside the supplied exclusion list. The entries below describe the JetBrains integration or its supported environment, rather than re-announcing the previously covered Copilot app, model, evaluation, or Agent 365 launches. [5]

| Product family | Product | Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites | Official source / publication |
|---|---|---|---|---|---|---|---|---|---|
| Developer tools | GitHub Copilot in JetBrains | Cloud sandbox | Isolated GitHub-hosted sessions run commands, tests, and code, including parallel sessions without consuming the same local resources. | **Public preview** | November 17 release; **phased rollout** | NS | JetBrains developers | Plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Remote access | Opt-in access to chats across Copilot clients, including VS Code and the Copilot app. | **Public preview** | November 17 release; **phased rollout** | NS | Developers working across clients | Plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Browser use | A browser-use plugin works with GitHub Copilot in Chrome to navigate, read, and interact with pages. | **Public preview** | November 17 release; separate rollout date NS | NS | Developers using browser-connected workflows | GitHub Copilot in Chrome integration; plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | On-device voice dictation | Dictation produces an editable chat draft before the user sends it. | **Public preview** | November 17 release; separate rollout date NS | NS | Developers using voice input | Supported native plugin package and **Editor Preview enabled**; plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Split-mode remote development | Chat and editor UI run locally while the Copilot backend runs remotely. | **Supported; GA/preview label NS** | Included in November 17 release | NS | Remote-development users | Supported JetBrains environment; plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Session controls and visibility | Adds session timestamps and deletion, steer-and-queue, inline model/token information, shorter worktree names, and organization usage details. | **Release update; maturity label NS** | November 17 release | NS | Developers and organization users | NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Copilot Fusion management | Handles enterprise-managed tier defaults while preserving available tiers and saved choices. | **Release update; maturity label NS** | November 17 release | NS | Enterprise developers and administrators | Enterprise-managed settings apply; exact plan requirement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Enterprise-managed provider controls | Enterprise settings can disable Claude and Codex unless an administrator grants an exception. | **Release update; maturity label NS** | November 17 release | NS | Enterprise administrators | Enterprise policy controls; exact plan requirement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Agent-powered code review | Code review uses the Copilot agent review engine. | **Release update; maturity label NS** | November 17 release | NS | Code authors and reviewers | NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | Java modernization findings | Displays modernization findings in the Problems View on supported IDEs. | **Release update; maturity label NS** | November 17 release | NS | Java developers | Supported IDE; plan entitlement NS | S2, Nov. 17, 2026 [5] |
| Developer tools | GitHub Copilot in JetBrains | End of IDE 2025.2 support | Ends support for JetBrains IDE 2025.2; users must upgrade to **2025.3 or later**, with **2026.2 or later recommended**. | **Retirement** | November 17 release | Not region-specific in the notice | Administrators and developers on older IDEs | Supported IDE version required; licensing change NS | S2, Nov. 17, 2026 [5] |

The immediate operational action is to check IDE versions and preview settings before enabling the new experiences. The post does **not** establish that every preview is included in every Copilot subscription.

**Case study - remote development versus cloud sandbox:** Split mode changes where the existing IDE components run; cloud sandbox provides isolated hosted execution sessions and is explicitly a phased public preview. These are different mechanisms and should remain separate catalogue entries even though both reduce dependence on a purely local development environment. [5]

## Logic Apps Automation: A Regional Preview Refresh, Not GA

The dedicated Logic Apps Automation post was published on **November 17, 2026**. It describes an Ignite preview refresh covering authoring, AI-assisted decisions, connectivity, networking, and hosting. [14]

| Product family | Product | Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites | Official source / publication |
|---|---|---|---|---|---|---|---|---|---|
| Azure integration | Logic Apps Automation | Azure automation built-in connectors | Adds built-in connector support for Azure automation scenarios. | **Public preview refresh** | Rollout begins at Ignite; individual feature date NS | Regional rollout described below | Automation builders and Azure operators | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | Templates | Adds templates to accelerate automation authoring. | **Public preview refresh** | Ignite rollout; exact day NS | Regional rollout described below | Automation makers | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | Refreshed designer | Updates the automation authoring experience. | **Public preview refresh** | Ignite rollout; exact day NS | Regional rollout described below | Automation makers | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | Managed AI models | Adds managed AI model support to automation. | **Public preview refresh** | Ignite rollout; exact day NS | Regional rollout described below | AI-enabled workflow builders | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | Decision actions | Adds decision capabilities within automation workflows. | **Public preview refresh** | Ignite rollout; exact day NS | Regional rollout described below | Workflow and decision-automation builders | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | VNet support | Adds virtual-network support. | **Public preview refresh** | Ignite rollout; exact day NS | Regional rollout described below | Enterprise integration and network teams | NS | S3, Nov. 17, 2026 [14] |
| Azure integration | Logic Apps Automation | Re-platformed hosting | Updates the underlying hosting platform for the automation preview. | **Public preview refresh** | Rollout begins at Ignite and takes approximately a couple of weeks | Expansion to **most Azure public regions**; exhaustive region list NS | Automation operators and platform teams | NS | S3, Nov. 17, 2026 [14] |

The regional expansion is a rollout characteristic, not an additional product announcement. "Most Azure public regions" also does not establish Azure Government, sovereign-cloud availability, or simultaneous availability of every feature in every region. [14]

For deployment decisions, treat the post as a preview refresh with a staged regional window. Do not convert the approximate rollout duration into an exact worldwide availability date.

## Defender: One Emerging-Threats Experience With Multiple Facets

A separate Microsoft security-team post dated **November 17, 2026** announces a zero-day and emerging-threats experience in Microsoft Defender. Its widgets, views, filters, and notifications form one experience and are therefore grouped below. [15]

| Product family | Product | Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites | Official source / publication |
|---|---|---|---|---|---|---|---|---|---|
| Security | Microsoft Defender | Zero-day and emerging-threats experience | Threat tags, a zero-day widget, a latest-threats view, industry/region filters, and email notifications help users follow emerging threats. | **Public preview** | Announced at Ignite on November 17; separate rollout day NS | Deployment regions NS | SOC analysts and threat-intelligence teams | NS | S4, Nov. 17, 2026 [15] |

**Important distinction:** the article's **region filters** describe how users examine threat intelligence; they are not a statement of service deployment regions. Likewise, the presence of a Threat Intelligence Agent elsewhere in the article does not, by itself, establish a separately dated Ignite launch or a particular license entitlement. [15]

The practical opportunity is more focused threat triage. The procurement risk is assuming that a feature described under the Defender brand is included in every Defender subscription; the announcement does not supply that entitlement matrix.

## December 1-2: Commercial Dates And Status-Change Boundaries

**No actual December 1-2 preview-to-GA transition is established by the official sources supporting this catalogue.** There are, however, explicit commercial effective dates and future availability commitments worth retaining.

### Official commercial follow-through

The following details come from an additional official Microsoft partner recap published on **November 19, 2026**. They are commercial follow-through, not four additional software GA launches. [6]

| Product family | Product | Capability / offer | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites | Official source / publication |
|---|---|---|---|---|---|---|---|---|---|
| Microsoft 365 licensing | Copilot in 30 trial | Replacement transaction SKU | Partners must use Product ID/SKU ID **CFQ7TTBZWGG1:0008** to continue transacting the trial. | **Commercial / SKU change** | **Required from December 1, 2026** | NS | Transacting partners | New trial SKU required | S5, Nov. 19, 2026 [6] |
| Microsoft 365 licensing | Microsoft 365 E7 | AI Activation Offer | Qualifying subscriptions receive **USD 7,500 in Copilot Credits for six months** at no additional charge under the offer. | **Pricing / promotional offer** | Offer runs through **March 31, 2027** | NS | CSP partners and qualifying customers | New CSP subscription with **at least 300 E7 licenses** | S5, Nov. 19, 2026 [6] |
| Microsoft 365 licensing | Copilot in 30 trial | Trial-offer extension | Extends the trial offer. | **Pricing / promotional extension** | Through **March 31, 2027** | NS | Partners and trial customers | Detailed eligibility NS | S5, Nov. 19, 2026 [6] |
| Business applications licensing | Dynamics 365 Business Central + Copilot | Upcoming offer | Announces the start of a Business Central and Copilot offer; detailed commercial terms are not established here. | **Coming soon / commercial offer** | **January 1, 2027** | NS | Business Central customers and partners | NS | S5, Nov. 19, 2026 [6] |

The December 1 SKU requirement is the clearest dated change in this set. It should be tracked by partner operations separately from product engineering's GA and preview calendar.

### Later publications that do not establish later GA

| Publication | Publication date | What it establishes | Catalogue treatment |
|---|---|---|---|
| Copilot Studio product announcement, S1 | Nov. 18, 2026 | Dedicated agent accounts are scheduled for **December public preview**, without an exact day. [7] | Future preview commitment, not December GA. |
| .NET decision-powered agent article, S6 | **Dec. 1, 2026** | Refers back to Microsoft-Decision-1.1 being announced at Ignite and describes GA in Foundry plus image input. [17] | The article date does not establish a December 1 GA transition; the underlying model announcement is already in the excluded coverage. |
| Microsoft 365 Ignite community recap, S7 | **Nov. 25, 2026** | Covers community, adoption, champions, and workshops. [13] | No additional product release or status transition retained. |

A later tutorial or recap can provide useful implementation context without changing availability. In particular, the .NET article should not be used to manufacture a new .NET, Visual Studio, or model GA date.

## Priority-Product Coverage And Unconfirmed Government Rollouts

The table below distinguishes retained additions from areas where this answer does **not** establish an additional eligible announcement. A blank incremental result is not a claim that Microsoft made no announcement for that product.

| Requested area | Result in this catalogue | Boundary that matters |
|---|---|---|
| Security Copilot | No additional event-specific record retained | The Security Copilot what's-new page available here has an April 2026 latest section, not a qualifying November/December event update. [21] |
| Microsoft Teams | No additional confirmed main-catalogue entry | Previously supplied developer and Copilot coverage is not counted again; government rollout leads below remain unconfirmed. |
| Power Automate | No additional Ignite-attributed record retained | Desktop flowchart and template leads do not establish an Ignite announcement or a December status change in this answer. [32] |
| Power Pages | No additional confirmed main-catalogue entry | The reported MCP date change below remains secondary-only here. [32] |
| Copilot Studio | Eight capability-level records above | GA, public preview, and scheduled December preview are separated. [7] |
| Purview and Entra | No additional record retained beyond supplied coverage | No new license, region, or GCC entitlement is inferred from the excluded headline posts. |
| Intune | No additional event-attributed record retained | The monthly page's service 2611 section is labelled **week of November 16**, which alone does not establish an Ignite announcement. [3] |
| Windows 365 and Azure Virtual Desktop | No additional distinct Ignite record retained | DirectStream appears in both product contexts. The AVD page describes gradual renaming without a functionality or pricing change; it is not counted as another launch. [1] |
| Microsoft Fabric | No additional confirmed record retained | A Power BI-specific lead did not establish sufficient official publication and feature details for inclusion here. |
| Azure Monitor, AKS, and Azure Container Apps | No additional distinct record retained | Their supplied Ignite roundups are not repackaged as new findings. |
| Visual Studio | No additional eligible release retained | The November update is dated **November 10**, before the event, without an established Ignite announcement link. [2] |
| .NET | December 1 explanatory article retained only in the date watch | It is not treated as a new framework or model launch. [17] |
| Exchange Online | No additional confirmed record retained | On-premises Exchange security leads must not be relabelled as Exchange Online announcements. |
| Viva | No additional distinct record retained | The supplied Viva Engage Ignite source is not counted again. |
| Microsoft Defender | Emerging-threats public preview retained | Endpoint, Sentinel, and vulnerability-shielding announcements already supplied are not repeated. |
| Healthcare, retail, manufacturing, and financial services | No additional fully specified record retained | Industry-specific licensing, regional availability, and Ignite attribution are not supplied by the retained announcements. |
| Public sector / GCC / GCC High | Secondary rollout leads only, below | Commercial availability does not establish government-cloud availability. |

The largest remaining uncertainty is not whether these products exist or have release activity; it is whether a particular feature is an **additional Ignite announcement**, rather than a repeat, an unrelated monthly update, or a later tutorial.

### Secondary-only rollout and date leads

These are **not verified on an official Microsoft or GitHub page in this catalogue** and are **not included as confirmed announcements**. Dates are reported claims, not deployment commitments.

| Product / capability | Reported status or timing | Geography / audience claim | Licensing prerequisites | Source and publication | Official-verification flag |
|---|---|---|---|---|---|
| Agent 365 Business Analytics | December CY2026 roadmap timing | Appears in a GCC High-oriented roundup; actual government availability not established | NS | U1, Nov. 24, 2026 [31] | **Unverified**; no exact official announcement established |
| Teams meeting-artifact sensitivity-label inheritance | December CY2026 roadmap timing | Government rollout scope not established | NS | U1, Nov. 24, 2026 [31] | **Unverified** |
| Planner tab in shared/private channels | January CY2027 roadmap timing | GCC, GCC High, and DoD are named | NS | U1, Nov. 24, 2026 [31] | **Unverified**; not a December GA confirmation |
| Power Pages MCP server | Secondary recap says GA moved from December to **January 2027** | NS | NS | U2, publication date NS [32] | **Unverified date change**; do not treat as an official commitment |
| Copilot Studio Python code node | Secondary recap gives **December 1** | NS | NS | U3, Nov. 22, 2026 [33] | **Unverified**; no official December 1 GA confirmation established |
| Copilot Studio document generation | Secondary recap gives **December 3** | NS | NS | U3, Nov. 22, 2026 [33] | **Unverified future date** |
| Dataverse agent users | Secondary recap gives **December 8** | NS | NS | U3, Nov. 22, 2026 [33] | **Unverified future date** |

These leads belong on a watchlist, not a production rollout calendar. In particular, none justifies converting commercial Teams availability into GCC High availability or converting a December roadmap month into a confirmed GA day.

## Synthesis

The additional material separates into four different release mechanisms. Copilot Studio mixes maturity transitions with future previews; JetBrains packages client-specific capabilities and compatibility changes; Logic Apps expands an existing preview; Defender introduces an analyst-facing preview experience. [7][5][14][15]

| Product area | Mechanism | Availability scope | Main trade-off or risk | Recommended action |
|---|---|---|---|---|
| Copilot Studio | GA transitions, new previews, and a future account model | Capability-specific; December accounts are only a scheduled preview | Treating all capabilities as equally production-ready | Plan separately for GA adoption and preview evaluation |
| GitHub Copilot in JetBrains | IDE integration and supported-environment update | Four labelled previews, several release changes, and one support retirement | Preview configuration and unsupported IDE versions | Upgrade IDEs first; validate preview settings and enterprise policies |
| Logic Apps Automation | Preview authoring, AI, networking, and hosting refresh | Staged expansion to most Azure public regions | Assuming GA or universal regional availability | Check the target region and preview constraints before deployment |
| Microsoft Defender | Consolidated emerging-threats discovery | Public preview; entitlement and deployment-region details NS | Confusing analytical region filters with service availability | Evaluate SOC utility and confirm tenant entitlement separately |
| Partner commercial offers | SKU and promotional terms | Explicit transaction dates and qualification thresholds | Confusing a commercial effective date with a software release | Route changes to licensing and partner operations |

The non-obvious tension is between **publication timing** and **availability timing**. A November announcement can have a December operational deadline; a December tutorial can describe a capability already announced at Ignite. Neither relationship, by itself, creates a new GA event. [6][17]

The decision-ready conclusion is therefore narrow but useful: retain the additional product-specific records above, preserve their exact maturity labels, act on the **December 1 trial SKU requirement**, and keep the claimed December government and Copilot Studio dates outside the confirmed rollout calendar until an official product notice establishes them.

## References

### Official Microsoft and GitHub sources

**S1. Build and manage business processes with Microsoft Copilot Studio** - November 18, 2026. [7]  
https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-and-manage-business-processes-with-microsoft-copilot-studio/

**S2. GitHub Copilot in JetBrains, Ignite releases** - November 17, 2026. [5]  
https://github.blog/changelog/2026-11-17-github-copilot-in-jetbrains-ignite-releases

**S3. What's new in Logic Apps Automation at Ignite 2026** - November 17, 2026. [14]  
https://techcommunity.microsoft.com/blog/integrationsonazureblog/what%E2%80%99s-new-in-logic-apps-automation-at-ignite-2026/4573645

**S4. Threat intelligence that moves at the speed of the threat** - November 17, 2026. [15]  
https://techcommunity.microsoft.com/blog/microsoft-security-blog/threat-intelligence-that-moves-at-the-speed-of-the-threat-what%E2%80%99s-new-at-microsof/4573823

**S5. Microsoft Ignite recap: Key takeaways for AI Business Solutions partners** - November 19, 2026. [6]  
https://microsoftpartners.microsoft.com/abs/Blog/?title=Microsoft+Ignite+recap%3A+Key+takeaways+for+AI+Business+Solutions+partners

**S6. Build a decision-powered .NET agent with Microsoft Agent Framework and Microsoft Foundry** - December 1, 2026. [17]  
https://devblogs.microsoft.com/dotnet/build-a-decisionpowered-dotnet-agent-with-microsoft-agent-framework-and-microsoft-foundry/

**S7. Microsoft Ignite 2026 recap: Celebrating community, connection, and the power of learning** - November 25, 2026. [13]  
https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-ignite-2026-recap-celebrating-community-connection-and-the-power-of-le/4576748

**Supporting chronology: Introducing the customer conversation harness in Microsoft Copilot Studio** - October 21, 2026. Used only to explain the subsequent Ignite GA transition, not counted as an eligible pre-event announcement. [18]  
https://techcommunity.microsoft.com/blog/copilot-studio-blog/introducing-the-customer-conversation-harness-in-microsoft-copilot-studio/4563954

**Supporting product history: What's new in Microsoft Security Copilot** - latest section available here: April 2026; page update April 17, 2026. [21]  
https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security

**Supporting product history: What's new in Microsoft Intune** - relevant section: service 2611, week of November 16, 2026. [3]  
https://learn.microsoft.com/en-us/intune/whats-new/

**Supporting product history: What's new in Azure Virtual Desktop** - relevant section: November 2026; individual entry publication day not stated here. [1]  
https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new

**Supporting product history: Visual Studio releases** - November update released November 10, 2026. [2]  
https://learn.microsoft.com/en-us/visualstudio/releases

### Secondary sources - unverified leads only

**U1. GCC High Microsoft 365 roadmap updates** - November 24, 2026. [31]  
https://go-planet.com/gcc-high-in-the-know/gcc-high-microsoft-365-roadmap-updates-november-24-2026/

**U2. Power Platform November 2026 and December preview** - publication date not established here. [32]  
https://www.benschmark.eu/blog/power-platform-november-2026-and-december-preview/

**U3. Microsoft Ignite 2026 recap** - November 22, 2026. [33]  
https://www.aguilera.ch/en/blog/2026-11-microsoft-ignite-2026-le-recapitulatif-complet/

## References

1. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
2. *Visual Studio 2026 release notes | Microsoft Learn*. https://learn.microsoft.com/en-us/visualstudio/releases
3. *What's new in Microsoft Intune - Microsoft Intune | Microsoft Learn*. https://learn.microsoft.com/en-us/intune/whats-new/
4. *Leading Frontier Transformation together at Microsoft Ignite 2026 *. https://partner.microsoft.com/en-us/blog/article/microsoft-ignite-2026
5. *GitHub Copilot in JetBrains, Ignite releases - GitHub Changelog*. https://github.blog/changelog/2026-11-17-github-copilot-in-jetbrains-ignite-releases
6. *Microsoft Ignite recap: Key takeaways for AI Business Solutions partners*. https://microsoftpartners.microsoft.com/abs/Blog/?title=Microsoft+Ignite+recap%3A+Key+takeaways+for+AI+Business+Solutions+partners
7. *Build and manage business processes with Microsoft Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-and-manage-business-processes-with-microsoft-copilot-studio
8. *Teams Release notes for Government Cloud feature releases - Office release notes | Microsoft Learn*. https://learn.microsoft.com/en-us/officeupdates/governmentchannel
9. *What's new in Microsoft Defender XDR - Microsoft Defender XDR | Microsoft Learn*. https://learn.microsoft.com/en-us/defender-xdr/whats-new
10. *What's New? - Microsoft Fabric | Microsoft Learn*. https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new?tabs=current
11. *What's new in Windows 365 for Agents | Microsoft Learn*. https://learn.microsoft.com/en-us/windows-365/agents/whats-new
12. *What's new in Windows 365 Enterprise | Microsoft Learn*. https://learn.microsoft.com/en-us/windows-365/enterprise/whats-new
13. *Microsoft Ignite 2026 Recap: Celebrating Community, Connection, and the Power of Learning Together | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-ignite-2026-recap-celebrating-community-connection-and-the-power-of-le/4576748
14. *What’s new in Logic Apps Automation at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/what%E2%80%99s-new-in-logic-apps-automation-at-ignite-2026/4573645
15. *Threat intelligence that moves at the speed of the threat: What’s new at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-security-blog/threat-intelligence-that-moves-at-the-speed-of-the-threat-what%E2%80%99s-new-at-microsof/4573823
16. *Ignite 2026: The next era of AI starts with the infrastructure beneath it | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurecompute/ignite-2026-the-next-era-of-ai-starts-with-the-infrastructure-beneath-it/4574943
17. *Build a .NET decision agent with Microsoft Agent Framework and Foundry - .NET Blog*. https://devblogs.microsoft.com/dotnet/build-a-decisionpowered-dotnet-agent-with-microsoft-agent-framework-and-microsoft-foundry/
18. *Introducing the customer conversation harness in Microsoft Copilot Studio*. https://techcommunity.microsoft.com/blog/copilot-studio-blog/introducing-the-customer-conversation-harness-in-microsoft-copilot-studio/4563954
19. *Microsoft Teams Blog | Microsoft Community Hub*. https://techcommunity.microsoft.com/category/microsoftteams/blog/microsoftteamsblog
20. *Power Pages - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-pages
21. *What's new in Microsoft Security Copilot? | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security
22. *Power Automate - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-automate
23. *Delegate shared business processes to agents that are more persistent and proactive | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/delegate-shared-business-processes-to-agents-that-are-more-persistent-and-proactive-with-microsoft-copilot-studio/
24. *Visual Studio Blog*. https://devblogs.microsoft.com/visualstudio
25. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
26. *What’s New in Microsoft Copilot | November 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/what%E2%80%99s-new-in-microsoft-copilot--november-2026/4576395
27. *Turn AI ambition into real business value with Power Platform  - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/2026/11/18/turn-ai-ambition-into-real-business-value-with-power-platform/
28. *Ignite 2026: What's new in Microsoft Defender & Sentinel | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975
29. *What’s New in Microsoft Intune at Ignite*. https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-ignite/4570003
30. [
Ignite 2026 Digest | EighTwOne (821)	](https://eightwone.com/2026/11/25/ignite-2026-digest/)
31. *GCC High Microsoft 365 Roadmap Updates - November 24, 2026 - Planet Technologies*. https://go-planet.com/gcc-high-in-the-know/gcc-high-microsoft-365-roadmap-updates-november-24-2026/
32. *Power Platform in November 2026: What Shipped and What December Brings | Benschmark*. https://www.benschmark.eu/blog/power-platform-november-2026-and-december-preview/
33. *Microsoft Ignite 2026: the complete recap — Michel Aguilera*. https://www.aguilera.ch/en/blog/2026-11-microsoft-ignite-2026-le-recapitulatif-complet/
34. *Microsoft Ignite Announcements Nov 2026 | James Serra's Blog*. https://www.jamesserra.com/archive/2026/12/microsoft-ignite-announcements-nov-2026/
35. *Create Desktop Flow Templates in Power Automate - Power Automate | Microsoft Learn*. https://learn.microsoft.com/en-us/power-automate/desktop-flows/create-desktop-flow-templates
36. *Use Power Pages MCP server capabilities | Microsoft Learn*. https://learn.microsoft.com/en-us/power-platform/release-plan/2025wave2/power-pages/use-power-pages-mcp-server-capabilities
37. *Announcing public preview for Windows Remote Recovery on Azure VMs | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurecompute/announcing-public-preview-for-windows-remote-recovery-on-azure-vms/4576401
38. *Use flowchart mode in Power Automate for desktop (preview) - Power Automate | Microsoft Learn*. https://learn.microsoft.com/en-us/power-automate/desktop-flows/flowchart-flow-designer
39. *Mission Forward: Take another look at Copilot for Government | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/mission-forward-take-another-look-at-copilot-for-government/4574881
40. *Extend clinical workflows with Dragon Copilot AI Apps and Agents in Microsoft Marketplace | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/healthcareandlifesciencesblog/extend-clinical-workflows-with-dragon-copilot-ai-apps-and-agents-in-microsoft-ma/4548688
41. *Direct Virtualization: A New Foundation for Agentic AI in Azure | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurecompute/direct-virtualization-a-new-foundation-for-agentic-ai-in-azure/4573925
42. *Important changes (deprecations) coming in Power Platform - Power Platform | Microsoft Learn*. https://learn.microsoft.com/en-us/power-platform/important-changes-coming
43. *What’s New in Azure Confidential Computing — Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureconfidentialcomputingblog/what%e2%80%99s-new-in-azure-confidential-computing-%e2%80%94-ignite-2026/4573909
44. *Ask your database estate a question: Copilot in Database Hub is now in public preview | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuresqlblog/ask-your-database-estate-a-question-copilot-in-database-hub-is-now-in-public-pre/4572704
45. *What's new across Microsoft SQL at Microsoft Ignite 2026 - Azure SQL Dev Corner*. https://devblogs.microsoft.com/azure-sql/whats-new-across-microsoft-sql-at-microsoft-ignite-2026/
46. *Announcing Decision APIs as actions in Azure Logic Apps | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/integrationsonazureblog/announcing-decision-apis-as-actions-in-azure-logic-apps/4573643
47. *Microsoft Dragon Copilot 5.0 | Microsoft Learn*. https://learn.microsoft.com/en-us/industry/healthcare/dragon-copilot/whats-new/5-0
