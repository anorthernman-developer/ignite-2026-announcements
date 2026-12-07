# Ignite 2026 Additions and December Availability Changes

## Executive Summary

- **Fabric Implementation Detail**: The **17 November 2026** Fabric feature summary provides additional notebook, environment-management, dataflow and data-agent capabilities beyond the platform-level announcements. Keep their individual preview and GA labels separate. [4]
- **Marketplace Commercial Changes**: Microsoft's **19 November** Marketplace post distinguishes available purchasing improvements and expansion into Saudi Arabia and Malaysia from planned support for private offers in **16 currencies**. Do not treat the whole commercial package as already available. [26]
- **Industrial IoT Additions**: A **2 December** Azure recap explicitly connects its announcements to Ignite and adds industrial data-routing, OneLake, smaller-deployment and device-management details. Its publication date is not an availability date. [13]
- **December Recaps Are Not Transitions**: The Entra roundup published **3 December** and Windows 365 recap published **4 December** provide useful status evidence, but do not establish that every listed GA feature changed status after 2 December. [6][5]
- **Government Dates Need Qualification**: Microsoft's government post targets compliant Copilot web search for **Q2 2027**, subject to engineering and compliance work. It is not a December 2026 GA announcement. [15]
- **December GA Remains Unconfirmed**: I did not establish a dated **3-7 December 2026** preview-to-GA transition for the retained additions below. The December milestones identified later in this report are either expected rollout windows, previously announced targets, or recaps without a transition date. [6][5][24]

**Scope:** This is a conservative supplement as of **7 December 2026**. The main catalogue contains additional product-level capabilities supported by official event or event-recap sources. A separate section identifies official monthly updates whose individual Ignite attribution, novelty against your exclusions, or transition date remains unresolved. Those are not counted as verified net-new Ignite announcements.

**Reading the catalogue:** “Not stated” means the cited announcement does not establish the field; it does not mean worldwide availability, no license requirement, or free use. Where Microsoft says only “preview,” I preserve that wording rather than inventing a public/private classification. Audience labels describe the functional users of the capability, not a licensing entitlement.

## 1. Fabric: Granular Engineering and Dataflow Additions

**Official source for every F-series entry:**

`https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311`

**Publication date: 17 November 2026.** The post is an event-day product summary and links its broader context to the Ignite announcements. [4]

### Capabilities and announcement status

| ID | Product family | Product | Capability | Short description | Status stated by Microsoft |
|---|---|---|---|---|---|
| F1 | Microsoft Fabric | Fabric notebooks | Power Query in notebooks | Execute Power Query M using existing Fabric connections; includes gateway-supported access to on-premises sources. Initial support is read-only. | Preview; public/private classification not stated. [4] |
| F2 | Microsoft Fabric | Fabric environments | Environment publishing-log API | Retrieve environment publishing logs programmatically for monitoring and troubleshooting. | Preview. [4] |
| F3 | Microsoft Fabric | Fabric environments | JFrog Artifactory integration | Obtain environment packages and dependencies from enterprise-managed Artifactory repositories. | Preview. [4] |
| F4 | Microsoft Fabric | Data Engineering | Materialized Lake View optimal refresh for updates and deletes | Incrementally process eligible changes instead of requiring a complete recomputation. | Preview. [4] |
| F5 | Microsoft Fabric | Fabric data agents | Datetime and time-zone awareness | Configure SQL data-source time-zone guidance for time-sensitive questions. | Available in the preview runtime; a separate feature-stage designation is not stated. [4] |
| F6 | Microsoft Fabric | Fabric data agents | Multiple SQL-instruction topics with Git | Maintain focused Markdown guidance topics, version them with Git, and let the agent select relevant instructions. | Preview. [4] |
| F7 | Microsoft Fabric | Dataflow Gen2 | New Copilot experience | New Copilot experience within Dataflow Gen2. | Preview. [4] |
| F8 | Microsoft Fabric | Dataflow Gen2 | PostgreSQL destination | Use PostgreSQL as a Dataflow Gen2 data destination. | GA. [4] |
| F9 | Microsoft Fabric | Dataflow Gen2 | Upgrade from Power BI Dataflows Gen1 | Upgrade to Dataflow Gen2 with CI/CD using the Upgrade Wizard or API. | GA. [4] |
| F10 | Microsoft Fabric | Dataflow Gen2 | Mapping Data Flow transforms | Mapping Data Flow transforms in Dataflow Gen2. | GA. [4] |
| F11 | Microsoft Fabric / Viva | Fabric Copy job | Viva Insights data ingestion | Bring Viva Insights data into an analytics platform through Copy job. | Preview. [4] |

The practical distinction is between new authoring or agent experiences and production-ready data-movement capabilities. In particular, PostgreSQL destinations and the Gen1 upgrade path carry GA labels, whereas Power Query in notebooks and enterprise package integration remain previews. [4]

### Availability, audience and licensing

The source URL and publication date above apply to **each** row below.

| ID | Availability date | Regions | Audience | Licensing prerequisites and other stated prerequisites |
|---|---|---|---|---|
| F1 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Notebook authors and data engineers | License/SKU not stated. Uses existing Fabric connections; on-premises access uses a supported gateway. |
| F2 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Fabric administrators, platform engineers and automation developers | License/SKU not stated. Applies to Fabric environment publishing. |
| F3 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Enterprise data-platform and dependency-management teams | License/SKU not stated. Requires the relevant Artifactory repository configuration. |
| F4 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Lakehouse and data-engineering teams | License/SKU not stated. Change Data Feed on sources and an appropriate `REFRESH_HINT UNIQUE(...)` are material technical conditions. |
| F5 | Reported 17 Nov 2026; separate rollout date not stated | Not stated | Data-agent authors and SQL data owners | License/SKU not stated. Preview runtime and data-source time-zone instructions apply. |
| F6 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Data-agent developers and teams reviewing SQL guidance | License/SKU not stated. Git integration applies to the versioned instruction topics. |
| F7 | Announced 17 Nov 2026; separate rollout date not stated | Not stated | Dataflow authors | License/SKU not stated in this announcement. |
| F8 | GA as reported 17 Nov 2026; separate effective date not stated | Not stated | Dataflow authors using PostgreSQL destinations | License/SKU not stated in this announcement. |
| F9 | GA as reported 17 Nov 2026; separate effective date not stated | Not stated | Power BI dataflow owners migrating to Fabric | License/SKU not stated in this announcement. |
| F10 | GA as reported 17 Nov 2026; separate effective date not stated | Not stated | Data-integration developers | License/SKU not stated in this announcement. |
| F11 | Preview as reported 17 Nov 2026; separate rollout date not stated | Not stated | Workplace-analytics and data-engineering teams | Fabric and Viva licensing requirements are not specified in the feature-summary entry. |

The connection, runtime and refresh prerequisites are stated in the corresponding product entries; they should not be substituted for a complete licensing determination. [4]

**Decision-ready implication:** Fabric provides the clearest set of granular additions in the reviewed material. For implementation planning, treat each feature as its own release unit rather than assigning the status of the wider Ignite platform announcement to all of them.

## 2. Marketplace: Available Purchasing Changes Versus Future Pricing

**Official source for every M-series entry:**

`https://partner.microsoft.com/en-us/blog/article/marketplace-post-ignite-2026`

**Publication date: 19 November 2026.** [26]

### Capabilities and commercial status

| ID | Product family | Product | Capability | Short description | Status stated by Microsoft |
|---|---|---|---|---|---|
| M1 | Microsoft Marketplace | Multiparty private offers | Saudi Arabia and Malaysia expansion | Expands the multiparty private-offer route into these markets. | Available; the post does not separately label the expansion GA. [26] |
| M2 | Microsoft Marketplace | Marketplace listings | Request custom pricing and terms | Customers can request a tailored commercial offer directly from an eligible listing, creating a partner lead. | Available; GA label not stated. [26] |
| M3 | Microsoft Marketplace | Private offers | Combined acceptance and purchase | Consolidates acceptance and purchase into one step. | Available; GA label not stated. [26] |
| M4 | Microsoft Marketplace | Private offers | Future-dated agreements | Aligns agreement start dates with planned deployment or renewal timing. | Available; GA label not stated. [26] |
| M5 | Microsoft Marketplace | Private offers | Pricing in 16 supported currencies | Partners will be able to price private offers in supported currencies. | Coming soon / pricing. [26] |
| M6 | Microsoft Marketplace | Multiparty private offers | Multivendor software-and-services offer | Combines software, professional services and ongoing managed services in one private offer. | Coming soon; planned for early 2027. [26] |

These changes affect different parts of a transaction. Custom-pricing requests improve offer discovery, combined acceptance and purchase reduces transaction steps, and future-dated agreements address timing. Currency support and multivendor packaging, however, remain forward-looking in this source. [26]

### Availability, audience and licensing

The source URL and publication date above apply to **each** row below.

| ID | Availability date | Regions | Audience | Licensing prerequisites and other stated prerequisites |
|---|---|---|---|---|
| M1 | Available as reported 19 Nov 2026; separate start date not stated | Saudi Arabia and Malaysia are the named additions | ISVs, channel partners and purchasing organizations | Subject to Marketplace multiparty-private-offer participation and eligibility; a separate product-license prerequisite is not stated. |
| M2 | Available as reported 19 Nov 2026; separate start date not stated | Not stated | Buyers seeking negotiated terms; publishers receiving leads | Publisher must enable the capability in Partner Center and republish the eligible listing. Separate license requirement not stated. |
| M3 | Available as reported 19 Nov 2026; separate start date not stated | Not stated | Private-offer purchasers and procurement administrators | An applicable private offer and purchasing eligibility; separate license requirement not stated. |
| M4 | Available as reported 19 Nov 2026; separate start date not stated | Not stated | Procurement, renewal and partner sales teams | Applicable private-offer/agreement eligibility; separate license requirement not stated. |
| M5 | Coming soon; exact date not stated | Currency-specific market availability not enumerated in the cited announcement | Publishers and customers transacting in supported currencies | Specific eligibility and license prerequisites not stated. |
| M6 | Planned for early 2027; exact date not stated | Markets where both the relevant multiparty-private-offer and professional-services capabilities are available | ISVs, services partners and enterprise buyers | Eligibility for the constituent Marketplace offer types; separate license prerequisite not stated. |

The geographic and eligibility qualifications matter: a named market expansion is not evidence that every Marketplace purchasing feature is available there under identical conditions. [26]

**Decision-ready implication:** Procurement teams can evaluate the available workflow changes now, but should not structure a transaction around the future currency or multivendor capabilities without a later availability confirmation.

## 3. Industrial IoT: Additional Ignite Detail Published on 2 December

**Official source for every I-series entry:**

`https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/`

**Publication date: 2 December 2026.** The article explicitly presents capabilities shared at Ignite 2026. [13]

The following industrial details are retained separately from the Azure Local, Sovereign Private Cloud and Foundry Local headlines already represented in your exclusions.

### Capabilities and announcement status

| ID | Product family | Product | Capability | Short description | Status stated by Microsoft |
|---|---|---|---|---|---|
| I1 | Azure IoT | Azure IoT Hub | Direct routing to Fabric Eventstreams | Routes IoT Hub data directly into Microsoft Fabric Eventstreams. | Capability reported; GA/preview stage not stated. [13] |
| I2 | Azure IoT | Azure IoT Operations 2610 | Analytics-ready OneLake tables | Brings industrial data into OneLake as tables ready for analytics. | Capability reported for version 2610; separate GA/preview label not stated. [13] |
| I3 | Azure IoT | Azure IoT Operations Essentials | Smaller-deployment option | Extends core edge-data capabilities to smaller deployments. | Announced; GA/preview stage not stated. [13] |
| I4 | Azure IoT | Azure IoT Operations / IoT Hub | MCP and inference connectivity | Built-in MCP server and gateway, together with an inference connector, support AI-connected industrial operations. | Preview; public/private classification not stated. [13] |
| I5 | Azure edge AI | Azure Local / Foundry Local / IoT Operations | Arm64 expansion | Expands the stack toward Arm64 scenarios for local vision-language-action models. | Expansion announced; release stage not stated. [13] |
| I6 | Azure IoT | Azure Device Registry | Governance for existing IoT Hub deployments | Adds support encompassing Azure Policy, auditing, certificate management and firmware-vulnerability findings. | Capability reported; GA/preview stage not stated. [13] |

The source connects industrial AI to data movement and device operations, not just model execution. Direct Fabric routing and analytics-ready tables address different steps in that chain; Device Registry concerns governance of the connected estate. [13]

### Availability, audience and licensing

The source URL and publication date above apply to **each** row below.

| ID | Availability date | Regions | Audience | Licensing prerequisites and other stated prerequisites |
|---|---|---|---|---|
| I1 | Ignite announcement; reported 2 Dec 2026; exact rollout date not stated | Not stated | IoT solution architects and streaming-data teams | License/SKU and billing prerequisites not stated; concerns IoT Hub-to-Fabric connectivity. |
| I2 | Version 2610 capability reported 2 Dec 2026; exact availability date not stated | Not stated | Industrial data engineers and Fabric analytics teams | License/SKU not stated; the named product version is Azure IoT Operations 2610. |
| I3 | Ignite announcement; reported 2 Dec 2026; exact rollout date not stated | Not stated | Operators of smaller industrial edge deployments | Essentials licensing, pricing and hardware requirements not stated. |
| I4 | Preview reported 2 Dec 2026; exact preview start date not stated | Not stated | Industrial AI developers and integration teams | License/SKU, enrollment and hardware prerequisites not stated. |
| I5 | Ignite announcement; reported 2 Dec 2026; exact rollout date not stated | Not stated | Edge-AI architects and device/platform builders | Arm64 is the named architecture; a supported-device list and licensing prerequisites are not stated. |
| I6 | Capability reported 2 Dec 2026; exact rollout date not stated | Not stated | IoT fleet operators, security and governance teams | Applies to existing IoT Hub deployments; license/SKU prerequisites not stated. |

These are functional audiences, consistent with the article's industrial and regulated-environment focus, rather than claims of sector-specific licensing. [13]

**Decision-ready implication:** These additions merit architecture review, but the recap alone does not support a production rollout commitment. Region, SKU, supported hardware and precise release-stage details remain material gaps.

## 4. Official Follow-Ups Requiring Event or Overlap Qualification

The following official pages are useful additions to the source inventory. Their contents should not automatically become net-new Ignite catalogue entries: some are monthly releases without individual event attribution, while others may overlap the excluded product roundups.

| Product | Official finding | Status, availability and audience | Licensing / regions | Publication or update date; exact official URL |
|---|---|---|---|---|
| Microsoft Entra ID Governance | User-centric access reviews extend review coverage to access packages, alongside groups and applications. | Public preview as reported in the December roundup; individual launch date not stated. Audience: access-review administrators. | Regions and license prerequisite not stated in the cited entry. | Published **3 Dec**, updated **4 Dec 2026**. `https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra-december-2026/4556459` [6] |
| Microsoft Entra provisioning | AD enforcement restricts designated AD users/groups so changes are made through Entra provisioning rather than direct AD modification. | GA as reported in the roundup; the source does not establish a post-2-Dec GA date. Audience: hybrid identity administrators. | Regions and license prerequisite not stated in the cited entry. | Same Entra source and dates above. [6] |
| Microsoft Teams | Intelligent call delegation. | Public preview; the roundup places the preview in November. Audience: Teams Phone users and administrators. | Region and license prerequisites not established here. | Published **4 Dec 2026**. `https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650` [16] |
| Microsoft Teams Rooms | Facilitator in Teams Rooms. | Public preview. Audience: meeting-room users and administrators. Individual release date not stated. | **Teams Rooms Pro** is required; regions not established here. | Same Teams source above. [16] |
| Microsoft Teams | Protection Skill for Facilitator detects voice phishing/social engineering involving external participants. | Public preview. Audience: organizations using the relevant meeting/Facilitator experience. Individual release date not stated. | Region and additional license prerequisites not established here. | Same Teams source above. [16] |
| Copilot Studio | Teams Phone Agent integration, including Customer Conversation or standard-harness options. | GA in the November update section; no dated December transition established. Audience: voice-agent builders. | Japan is specifically associated with standard-harness support in the entry; complete regional and licensing scope not stated here. | Learn page updated **3 Dec 2026**. `https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new` [12] |
| Power Pages | Discover and review sites through Power Platform inventory. | Public preview; administrators can discover sites across environments and query/export inventory. Individual rollout date not stated. | Global Administrator, Power Platform Administrator or Dynamics 365 Administrator role. Regions and license prerequisites not stated. | Published **19 Nov 2026**. `https://www.microsoft.com/en-us/power-platform/blog/power-pages/discover-and-review-power-pages-sites-with-power-platform-inventory-public-preview` [7] |
| Windows 365 / Azure Virtual Desktop | RemoteApp windowing enhancements, including moving/resizing, Snap, full-screen and multimonitor behavior. | GA in the Windows 365 recap; no effective GA date after 2 Dec established. Audience: RemoteApp users and administrators. | Regions and license prerequisites not stated in the recap entry. | Published **4 Dec 2026**. `https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779` [5] |
| Azure Virtual Desktop | RDP multipath and TURN support in Azure Government. | Listed in the AVD what's-new page; individual Ignite attribution and precise rollout date not established. Audience: government AVD administrators. | Azure Government; complete license prerequisites not stated in the entry. | Page updated **2 Dec 2026**. `https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new` [8] |
| Microsoft 365 Copilot for government | Compliant web search using a curated, regionally hosted index and administrative controls. | In development / coming soon; **Q2 2027 target**, subject to engineering, security, privacy and compliance work. Audience: government users and administrators. | **GCC and GCC High**. Specific licensing prerequisite not stated in the announcement. | Published **19 Nov 2026**. `https://techcommunity.microsoft.com/blog/publicsectorblog/mission-forward-take-another-look-at-copilot-for-government/4574881` [15] |

The Teams article is an October-December roundup, not an individually attributed Ignite release list. Likewise, the Power Pages post's event-window publication does not by itself prove that the feature was announced at Ignite. These rows preserve useful official evidence without converting timing coincidence into event attribution.

**Decision-ready implication:** Use these pages to enrich an existing capability register, but retain an “Ignite attribution/overlap unresolved” flag until the individual feature can be linked to the event and separated from an already-covered announcement.

## 5. Status Ledger: What Changed After 2 December?

**No actual preview-to-GA transition dated 3-7 December was verified for the retained catalogue entries.** The strongest late sources instead illustrate why article dates, page-update dates and availability dates must remain separate.

| Item | Official evidence | Correct interpretation as of 7 Dec 2026 |
|---|---|---|
| Entra guest lifecycle management | December roundup describes GA, but the already-covered Entra announcement also describes GA. [6][19] | Do not count as a newly established December transition. |
| Windows 365 / AVD RemoteApp enhancements | The 4 Dec recap reports GA; the AVD what's-new page updated 2 Dec also lists the enhancements. [5][8] | GA is supported. A post-2-Dec transition is not. |
| Copilot Studio Teams Phone Agent integration | Learn updated 3 Dec, but the capability sits in the November update section. [12] | Page maintenance on 3 Dec is not evidence that GA began that day. |
| Enhanced Copilot in Viva Engage | Product post says global rollout began in mid-November and was expected to finish in mid-December. [24] | Expected rollout completion, not a confirmed December GA date or a newly verified status change. |
| Entra External ID HTML/JavaScript customization | The already-covered Entra source gives a **7 Dec** full-availability target. [19] | Previously announced milestone; independent confirmation of completion was not established. |
| Microsoft Security December recap | The 3 Dec recap revisits Perception, identity, endpoint and security-operations announcements. [27] | Publication after the cutoff does not establish a new release-state transition. |

### Government roadmap and Message center

The government article links **Microsoft 365 roadmap item 571637** in connection with Copilot Cowork's GCC High direction. The article itself distinguishes the available GCC experience from GCC High coming later; it does not establish a completed GCC High rollout or a December GA date. [15]

Official roadmap link: `https://www.microsoft.com/en-us/microsoft-365/roadmap?id=571637`

No specific public Message center post or MC identifier was verified for an additional qualifying announcement. None is inferred from a blog, roadmap reference or tenant rollout expectation.

**Decision-ready implication:** Keep a separate “date status observed” field. For these sources, that field can be 3 or 4 December while the effective availability date remains earlier, unspecified or still prospective.

## 6. Priority-Product Coverage and Exclusions That Matter

This table addresses the requested product breadth without filling gaps with unsupported announcements.

| Requested area | Result and boundary |
|---|---|
| Security Copilot | No additional qualifying Ignite 2026 announcement was established outside the excluded security coverage. The reviewed Learn history places E5 inclusion in **November 2025**, not November 2026; it must not be recycled as new Ignite 2026 licensing news. Source: `https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security?cb=20261015T1358Z` [1] |
| Microsoft Teams | The December product roundup supplies the official preview details in Section 4. Individual Ignite attribution remains unresolved. [16] |
| Power Automate | No additional qualifying official event announcement was established. The Power Platform October feature-update post reviewed was published **10 November**, before the permitted window, without an established Ignite exception. Source: `https://www.microsoft.com/en-us/power-platform/blog/power-apps/whats-new-in-power-platform-october-2026-feature-update` [11] |
| Power Pages | Official 19 Nov inventory preview retained as an event-attribution-qualified follow-up, not a confirmed net-new Ignite item. [7] |
| Copilot Studio | December-updated Learn material adds status detail, but no dated post-2-Dec transition was established. [12] |
| Purview | No additional qualifying capability or December transition was established beyond the excluded security/data-governance coverage. |
| Intune | The weekly what's-new material contains additional operational releases, but their individual Ignite attribution was not established. The GCC High STIG audit-baseline entry also specifies an **Advanced Analytics** prerequisite; it is not treated here as a newly established Ignite announcement. Source: `https://learn.microsoft.com/en-us/intune/whats-new/` [3] |
| Windows 365 | The 4 Dec recap is useful status evidence, but its publication is not proof of a new GA event. RemoteApp is separated in Sections 4-5. [5] |
| Azure Virtual Desktop | RemoteApp and government transport details identified; event attribution and post-cutoff transition remain qualified. [8] |
| Microsoft Fabric | Additional granular capabilities catalogued in Section 1. [4] |
| Azure Monitor | Additional official deep dive found: `https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966`, published **17 Nov**, updated **28 Nov**. It covers external-agent observability, preview trace analytics, private-preview multimodal inspection and prospective telemetry pricing. These are not counted as net-new because feature-level separation from your excluded Monitor roundup was not established. [25] |
| Azure Kubernetes Service | No additional qualifying item was established beyond the excluded AKS/infrastructure sources. |
| Azure Container Apps | Official SRE Agent deep dive found: `https://techcommunity.microsoft.com/blog/appsonazureblog/azure-sre-agent-brings-on-demand-ai-powered-operations-to-your-aca-workloads/4573380`. It explicitly associates the portal preview with Ignite, but separation from the excluded Container Apps roundup was not established, so it is not counted again. The displayed date is **17 Nov**, while metadata indicates **15 Nov**. [10] |
| Visual Studio and .NET | No additional official product announcement was established with the required Ignite 2026 attribution and publication-window qualification. No inferred release or GA date is included. |
| Exchange Online | No additional qualifying official announcement was established. Exchange Server claims are not substituted for Exchange Online announcements. |
| Viva | Fabric Copy job ingestion is catalogued as F11. Enhanced Copilot in Viva Engage has an expected mid-December rollout completion, but is not treated as a new December GA event. Its product post requires a **Microsoft 365 Copilot license**. Source: `https://techcommunity.microsoft.com/blog/viva_engage_blog/introducing-the-enhanced-microsoft-copilot-in-viva-engage/4574225`, published **18 Nov**, updated **23 Nov 2026**. [4][24] |
| Microsoft Defender | The December Security recap supplies additional confirmation, but no additional feature or dated December transition was separated from the excluded Defender/Sentinel coverage. [27] |
| Entra | Two additional governance details appear in the December roundup; see Section 4. They are not assigned new December launch dates. [6] |
| Licensing and purchasing | Marketplace purchasing and pricing changes are catalogued in Section 2. No license-free or worldwide entitlement is inferred from a feature's GA label. [26] |
| Manufacturing | Industrial IoT capabilities are catalogued in Section 3; sector use does not establish an industry-specific SKU. [13] |
| Public sector | GCC/GCC High web-search direction and government AVD transport detail are retained with availability qualifications. [15][8] |
| Healthcare, retail and financial services | No additional sector-specific product/service announcement meeting the required official-source, Ignite-attribution and exclusion conditions was established in the reviewed material. |

These are evidence boundaries, not assertions that Microsoft made no other announcements. No unofficial feature claim is promoted into the main catalogue.

## Synthesis

The retained additions fall into three materially different release patterns. Fabric describes individually staged software capabilities; Marketplace changes transaction mechanics and commercial reach; industrial IoT describes an edge-to-cloud architecture whose release-stage and deployment qualifications are less fully specified in the recap. Government follow-ups introduce a fourth pattern: availability constrained by an explicitly prospective compliance timetable. [4][26][13][15]

| Dimension | Fabric additions | Marketplace additions | Industrial IoT additions | Government follow-ups |
|---|---|---|---|---|
| Mechanism | Authoring, dependency management, refresh and ingestion | Offer discovery, transaction workflow and commercial packaging | Edge connectivity, analytics integration and device governance | Compliant information access and cloud-specific rollout |
| Scope | Data engineers, dataflow owners and agent builders | Publishers, partners and enterprise procurement | Industrial operators and edge/data-platform architects | Government tenants and administrators |
| Evidence strength | Numerous explicit GA/preview labels | Clear distinction between available and coming soon | Several capabilities lack a precise release-stage label | Target quarter and cloud scope are explicit; completion is not |
| Time horizon | Mixed GA and preview | Available changes plus undated and early-2027 plans | Announced at Ignite, detailed in the 2 Dec recap | Web-search target is Q2 2027 |
| Principal planning risk | Assuming the platform headline makes every feature GA | Contracting around a future commercial capability | Assuming regions, hardware or entitlement from a recap | Treating a target or roadmap entry as completed deployment |

The non-obvious tension is that a later source can improve detail without changing availability. The December Entra and Windows recaps are valuable precisely because they explain the products, yet they are weak evidence for a *newly occurring* December transition. Conversely, the 2 December industrial article qualifies as event-related evidence because it explicitly links its capabilities to Ignite, despite publication after the conference. [6][5][13]

**Bottom line:** Add the Fabric, Marketplace and industrial-IoT capabilities above as the strongest source-supported supplement. Keep the qualified product follow-ups separate, and do not record a post-2-December GA transition or confirmed December GA date where the source establishes only a recap, an expected rollout window or a previously announced target.

## References

1. *What's new in Microsoft Security Copilot? | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security?cb=20261015T1358Z
2. *What's New? - Microsoft Fabric | Microsoft Learn*. https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new
3. *What's new in Microsoft Intune - Microsoft Intune | Microsoft Learn*. https://learn.microsoft.com/en-us/intune/whats-new/
4. *Fabric November 2026 Feature Summary | Microsoft Fabric Community*. https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311
5. *What’s new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779
6. *What's new in Microsoft Entra: December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra-december-2026/4556459
7. *Discover and review Power Pages sites with Power Platform inventory (public preview) - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-pages/discover-and-review-power-pages-sites-with-power-platform-inventory-public-preview
8. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
9. *GitHub - matthansen0/matts-ignite-2026-list: As comprehensive a list as possible of all updates from Microsoft Ignite 2026. · GitHub*. https://github.com/matthansen0/matts-ignite-2026-list
10. *Azure SRE Agent brings on-demand, AI-powered operations to your ACA workloads | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/azure-sre-agent-brings-on-demand-ai-powered-operations-to-your-aca-workloads/4573380
11. *What’s new in Power Platform: October/November 2026 feature update - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-apps/whats-new-in-power-platform-october-2026-feature-update
12. *What's new in Copilot Studio - Microsoft Copilot Studio | Microsoft Learn*. https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
13. *Deploy AI on your terms with capabilities announced at Ignite*. https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/
14. *What's new in Microsoft Purview | Microsoft Learn*. http://learn.microsoft.com/en-us/purview/whats-new
15. *Mission Forward: Take another look at Copilot for Government | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/mission-forward-take-another-look-at-copilot-for-government/4574881
16. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650
17. *Microsoft Fabric is Fueling Frontier Transformation | Microsoft Fabric Community*. https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/microsoft-fabric-is-fueling-frontier-transformation/5422989
18. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
19. *Microsoft Entra news announcements from Microsoft Ignite November 2026*. https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-entra-helps-you-stay-ahead-/4556456
20. *Agents built into your workflow: Get Security Copilot with Microsoft 365 E5 | Microsoft Security Blog*. https://www.microsoft.com/en-us/security/blog/2025/11/18/agents-built-into-your-workflow-get-security-copilot-with-microsoft-365-e5/
21. *Microsoft Marketplace Partner Digest - September 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/marketplace-blog/microsoft-marketplace-partner-digest---september-2026/4555004
22. *Accelerate healthcare innovation with Dragon Copilot apps and agents in Microsoft Marketplace | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/marketplace-blog/accelerate-healthcare-innovation-with-dragon-copilot-apps-and-agents-in-microsof/4548725
23. *Azure Container Apps Sandboxes, Now Generally Available | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/azure-container-apps-sandboxes-now-generally-available/4559125
24. *Introducing the enhanced Microsoft Copilot in Viva Engage | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_engage_blog/introducing-the-enhanced-microsoft-copilot-in-viva-engage/4574225
25. *Agent observability in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966
26. *Microsoft Marketplace: New announcements to power ecosystem growth*. https://partner.microsoft.com/en-us/blog/article/marketplace-post-ignite-2026
27. *What's new in Microsoft Security: December 2026 | Microsoft Security Blog*. https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026
28. *What's new with Sovereign Private Cloud at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurearcblog/whats-new-with-sovereign-private-cloud-at-microsoft-ignite-2026/4573886
29. *Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI | Microsoft Azure Blog*. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
30. *Microsoft Ignite 2026 | Book of News*. https://news.microsoft.com/events/ignite/2026/book-of-news/
