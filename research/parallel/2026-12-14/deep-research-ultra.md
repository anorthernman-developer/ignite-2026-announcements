# Ignite 2026: Additional Releases and December Availability Signals

## Executive Summary

- **GitHub Fusion Adds Distinct Release Details**: GitHub's **17 November 2026** Fusion update documents Visual Studio availability, GitHub Mobile beta availability, and selectable model-routing effort levels -> track these separately from the already-covered Copilot app, JetBrains, and individual model announcements. [50]
- **ERP Preview Is Not Work IQ Platform GA**: A **19 November** Dynamics 365 ERP deep dive describes ERP semantic access, an ERP MCP server, and business skills under a public-preview offering -> do not inherit a GA label from the broader Business Applications Work IQ announcement. [47]
- **Government Availability Adds Useful Granularity**: Microsoft's **19 November** government post says Edit with Copilot has shipped for Word, Excel, and PowerPoint in **GCC, GCC High, and DoD** -> record these cloud-specific availability details independently of commercial-cloud availability. [41]
- **December 9 Confirms Two GA Capabilities**: The Copilot Studio follow-up calls **agent memory** and the **customer conversation harness** GA -> record GA as confirmed by 9 December, but do not claim that either transitioned from preview after 8 December without a dated transition statement. [8]
- **Frontier And Preview Remain Distinct**: The same follow-up describes agent accounts as **Frontier preview**, while MCP apps and the msagent CLI are described simply as preview -> preserve those distinctions rather than normalizing everything to public preview or GA. [8]
- **Copilot Code GA Remains An Unverified Lead Here**: A **10 December** third-party Message center mirror claims GA, with standard-release rollout beginning in mid-December -> retain it as an actionable lead, not an officially verified status change. [51]
- **Some Follow-Ups Point To 2027, Not December GA**: Microsoft's **8 December** governance follow-up schedules compliant web search for commercial customers in **Q1 2027** and GCC/GCC High in **Q2 2027** -> do not classify these as December 2026 availability. [34]
- **Security Copilot Has A Historical Licensing Trap**: The inclusion documentation explicitly connects the E5 rollout to **Ignite 2025**, beginning **18 November 2025** -> do not catalogue that inclusion as a new Ignite 2026 announcement. [4]

**Scope:** This is a partial, evidence-backed catalogue through **14 December 2026**. Additional product-level details are separated from confirmations of already-covered announcements, adjacent releases without an established Ignite connection, and unverified leads. Broad platform launches from the supplied exclusion list are not counted again merely because another post repeats them.

In the tables, **N/S** means *not stated in the cited source*, not necessarily unavailable. An "as of" date confirms the documented state by that date; it is not an inferred launch date. Source identifiers resolve to exact URLs and publication/update dates in **References**.

## Additional Developer And ERP Announcement Details

### GitHub Fusion: Visual Studio, Mobile Beta, And Routing Controls

The dedicated Fusion changelog provides release details beyond the excluded GitHub announcements. It documents availability across github.com and Visual Studio, beta availability in GitHub Mobile, and model/effort controls. Importantly, the post is categorized as an improvement; it does not supply a blanket GA designation for every surface. [50]

| ID | Product family | Product | Capability | Short description | Status | Availability date/window | Regions | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| DEV-1 | Developer tools | GitHub Copilot Fusion | Visual Studio availability | Makes Fusion available through Visual Studio, alongside github.com. | Available; formal GA/preview classification N/S | Available as of 17 Nov 2026; separate rollout-start date N/S | N/S | Visual Studio developers | Eligible Copilot plan/SKU N/S | R1; 17 Nov 2026. [50] |
| DEV-2 | Developer tools | GitHub Copilot Fusion | GitHub Mobile beta | Adds Fusion to GitHub Mobile beta on iOS and Android. | Beta; public/private preview classification N/S | Beta available as of 17 Nov 2026; production mobile release described as coming shortly | N/S | Mobile Copilot users | Plan/SKU and beta enrollment requirements N/S | R1; 17 Nov 2026. [50] |
| DEV-3 | Developer tools | GitHub Copilot Fusion | Effort selection and model routing | Exposes Fusion in the model picker and allows effort selection; the documented routing includes Max, High, and Standard paths. | Available; formal release stage N/S | Documented 17 Nov 2026 | N/S | Developers choosing coding-agent effort/model behavior | Plan/SKU N/S | R1; 17 Nov 2026. [50] |

**Takeaway:** The mobile beta must remain distinct from production mobile availability. Likewise, a dated changelog improvement is not sufficient grounds to label all Fusion surfaces GA.

### Dynamics 365 ERP: Three Specific Building Blocks Under Public Preview

The ERP team's **19 November** post explicitly follows the Ignite announcement and gives the product-level mechanics: a semantic model for ERP questions, an MCP server for business actions, and reusable business skills. It also makes the ERP offering's public-preview status explicit. [47]

| ID | Product family | Product | Capability | Short description | Status | Availability date/window | Regions | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| ERP-1 | Business applications | Dynamics 365 ERP in Work IQ | ERP semantic model | Supports natural-language questions over common ERP entities and business context. | Public preview of the ERP offering | Available as of 19 Nov 2026; exact preview-start date N/S | N/S | ERP users, IT teams, administrators | Subject to administrator configuration, licensing, and organizational policy; exact SKU N/S | R2; 19 Nov 2026. [47] |
| ERP-2 | Business applications | Dynamics 365 ERP in Work IQ | ERP MCP server | Exposes ERP data and business logic so agents can update records and complete processes. | Public preview of the ERP offering | Available as of 19 Nov 2026 | N/S | ERP developers, administrators, process owners | Administrator configuration, licensing, and organizational policy apply; exact SKU N/S | R2; 19 Nov 2026. [47] |
| ERP-3 | Business applications | Dynamics 365 ERP in Work IQ | Business skills | Supplies reusable instructions, including built-in and custom skills; finance and operations skill collections are described as releasing, with more planned. | Public-preview context; individual skill collections have their own release sequencing | Initial finance/operations skills releasing as of 19 Nov 2026; further collections planned | N/S | Finance and operations teams, makers, administrators | Administrator configuration, licensing, and organizational policy apply; exact SKU N/S | R2; 19 Nov 2026. [47] |

**Takeaway:** Treat these as specific ERP preview capabilities, not as three separate platform launches. The important deployment boundary is that the broader Work IQ announcement does not automatically make every ERP action or skill production-ready.

## Government Rollouts And Partner Licensing Details

### Government Clouds: Shipped Editing, Model Updates, And A GCC High Boundary

The official government post was published during Ignite and provides cloud-specific information missing from generic commercial announcements. Its strongest explicit availability statement concerns Edit with Copilot across **GCC, GCC High, and DoD**. It also describes government model updates and the arrival of Viva Insights, although those passages do not disclose equivalent cloud-by-cloud licensing detail. [41]

| ID | Product family | Product | Capability | Short description | Status | Availability date/window | Regions/clouds | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| GOV-1 | Microsoft 365 | Copilot in Word, Excel, PowerPoint | Edit with Copilot in government clouds | Adds direct editing assistance in the three Office applications. | Shipped/available; formal GA terminology N/S in this passage | Available as of 19 Nov 2026 | GCC, GCC High, DoD; geographic region detail N/S | Government Office users | Exact government SKU and Copilot entitlement N/S | R3; 19 Nov 2026. [41] |
| GOV-2 | Microsoft 365 | Copilot for government | Updated chat models and Auto-select | Updates model access and automatic model selection in supported government environments. | Available; formal release stage N/S | Documented as available 19 Nov 2026 | Supported government clouds; exact feature-by-cloud matrix N/S | Government Copilot users | Exact SKU N/S | R3; 19 Nov 2026. [41] |
| GOV-3 | Employee experience | Microsoft Viva Insights | Government availability update | The government post states that Viva Insights has arrived. | Available; formal release stage N/S | Confirmed by 19 Nov 2026; separate rollout date N/S | Government context; precise GCC/GCC High/DoD breakdown N/S | Government organizations | Exact Viva/Microsoft 365 entitlement N/S | R3; 19 Nov 2026. [41] |

These statements do **not** establish equal availability for every government Copilot feature. The same post says Copilot Cowork is available in GCC while **GCC High is coming soon**, without a firm date. GCC Cowork itself is already covered by the supplied exclusion list; the additional value here is the GCC High boundary. [41]

### Partner Programs: An Incentive And A Trial Extension, Not A Universal Price Cut

The official partner announcement adds commercial-program details, rather than a new end-user product release. Those details should remain separate from general Copilot licensing claims. [6]

| ID | Product family | Product/service | Capability | Short description | Status | Availability date/window | Regions | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| LIC-1 | Partner commercial programs | Copilot Cowork CSP Activation Incentive | Partner activation incentive | Rewards eligible partners for qualifying activation and usage. | Pricing/commercial program; not a product GA milestone | Announced 18 Nov 2026; detailed program dates N/S | N/S | Eligible CSP partners | Partner eligibility and qualifying activation/usage apply; payment amounts and full terms N/S | R4; 18 Nov 2026. [6] |
| LIC-2 | Partner commercial programs | Copilot in 30 CSP trials | Trial-program extension | Extends the SMB-oriented Copilot Business demonstration/trial motion. | Trial/program extension | Extended through 31 Mar 2027 | N/S | CSP partners serving SMB customers | Program eligibility applies; exact customer eligibility and conversion terms N/S | R4; 18 Nov 2026. [6] |

**Takeaway:** Government-cloud rollout and partner-program eligibility are separate dimensions. Neither a commercial-cloud launch nor a CSP incentive proves availability or entitlement in GCC High or DoD.

## December 9 Copilot Studio Follow-Up: Confirmed States, Not Proven Transitions

The **9 December 2026** Copilot Studio product post explicitly revisits Ignite and provides the clearest official post-8 December follow-up identified. However, its publication date must not be substituted for an individual capability's original availability date. These rows are **status confirmations and additional implementation detail**, not an additional count of the broad Copilot Studio launch already covered in the supplied sources. [8]

| Product family | Product | Capability | Short description | Status stated on 9 Dec | Availability date | Regions | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|
| Power Platform | Copilot Studio | Agent memory | Maintains context across conversations and automated runs; makers guide memory behavior and users control personal memories. | **GA** | GA confirmed by 9 Dec; transition date N/S | N/S | Makers and agent users | Exact SKU, capacity, and entitlement N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio | Customer conversation harness | Supports agents engaging external audiences. | **GA** | GA confirmed by 9 Dec; transition date N/S | N/S | Organizations building customer-facing agents | Exact SKU/capacity N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio | Agent accounts | Gives supported agents their own Microsoft 365 identity for experiences including Teams and Outlook. | **Frontier preview** | Confirmed 9 Dec; enrollment/rollout date N/S | N/S | Eligible organizations and agent administrators | Eligibility required; precise license/SKU N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio | MCP apps | Displays interactive interfaces from connected MCP servers inside Copilot conversations. | Preview; public/private classification N/S | Confirmed 9 Dec; first-availability date N/S | N/S | Makers and connected-app users | N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio / Microsoft agent developer tooling | msagent CLI | Creates and deploys agents from a terminal, supports multi-turn testing/evaluation, and enables source-controlled workflows. | Preview; public/private classification N/S | Confirmed 9 Dec; first-availability date N/S | N/S | Professional developers and engineering teams | N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Power Platform Admin plugin in Copilot Cowork | Natural-language administration | Helps administrators inspect estate, ownership, sharing, capacity, and licensing information. | Preview; public/private classification N/S | Confirmed 9 Dec; first-availability date N/S | N/S | Power Platform administrators | Exact Copilot/Power Platform entitlement N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio | Spending management in Microsoft 365 admin center | Adds spending policies, limits, alerts, and Copilot Credit monitoring. | Opt-in capability; formal release stage N/S | Documented 9 Dec; rollout date N/S | N/S | Billing and Power Platform administrators | Opt-in applies; exact SKU and credit prerequisites N/S | R5; 9 Dec 2026. [8] |
| Power Platform | Copilot Studio | Computer use | Enables supported agents to use Edge to navigate applications, enter information, and perform tasks. | Expanded capability; formal release stage N/S | Documented 9 Dec; rollout date N/S | N/S | Organizations automating existing application interfaces | N/S | R5; 9 Dec 2026. [8] |

**Takeaway:** The source supports two GA confirmations, one Frontier confirmation, and several preview/availability details. It does **not** establish which of these changed status between 8 and 9 December. Agent identity, external conversation handling, and spending administration also have different operational prerequisites; they should not be treated as one enablement switch.

## December Status Watch: Confirmed, Scheduled, And Unverified

### Copilot Code: A Specific GA Lead That Still Needs An Official Notice

A third-party mirror of **Message center post MC1587361**, dated **10 December 2026**, says Copilot Code is becoming generally available beyond Frontier for eligible Microsoft 365 Copilot users. It describes a progressive standard-release rollout starting in mid-December and a deferred-release rollout starting in mid-January 2027. **The mirror is not an official Microsoft page, and the GA claim is not officially verified in this catalogue.** [51]

| Product family | Product | Capability | Short description | Status | Availability date/window | Regions | Audience | Licensing prerequisites | Source and publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| Microsoft 365 / development | Copilot Code | Broader availability beyond Frontier | Creates applications, dashboards, and trackers with Work IQ context. | **Unverified GA claim** | Mirror says standard release begins mid-Dec 2026; deferred release begins mid-Jan 2027; progressive rollout | Geographic and government-cloud scope N/S | Eligible Microsoft 365 Copilot users; administrators managing coding settings | Mirror specifies Microsoft 365 Copilot licensing and applicable spending policy | U1, third-party mirror of MC1587361; 10 Dec 2026. Exact official GA notice URL not established. [51] |

The mirrored notice also describes execution-location controls, sandbox settings, Work IQ permissions, and separate local-plugin policy controls. Those are useful administrative leads, but they inherit the same verification limitation as the GA claim. [51]

### December-Dated Documentation Does Not Automatically Mean A Post-8 December Change

| Product family | Product | Capability/release | Documented status or fact | Availability date | Regions | Audience | Licensing prerequisites | Ignite/post-8 December qualification | Official source; publication/update date |
|---|---|---|---|---|---|---|---|---|---|
| Azure AI | Foundry Agent Service | Hosted agents | Updated concept documentation describes managed hosting, identity, networking, and protocols; it does not establish GA for hosted agents on customers' own AKS. | No new GA date established | Protocols described as available in supported hosted-agent regions; this is not an own-AKS region declaration | Agent developers and platform teams | N/S in the relevant availability evidence | **No verified own-AKS preview-to-GA transition** established from this update | R13; updated 10 Dec 2026; original publication N/S. [43] |
| Analytics | Microsoft Fabric data agents | Topics | Listed as GA in December. | Dec 2026; exact day N/S | N/S | Data-agent builders and administrators | N/S | Official GA listing, but the page update does not prove a transition after 8 Dec or independently establish an Ignite announcement link | R12; updated 10 Dec 2026; original publication N/S. [16] |
| Analytics | Microsoft Fabric data agents | Schema-object descriptions | Listed as GA in December. | Dec 2026; exact day N/S | N/S | Data-agent builders and administrators | N/S | Same timing and event-link limitations as above | R12; updated 10 Dec 2026. [16] |
| Observability | Azure Monitor | Ingestion ID for OpenTelemetry | Dedicated product post announces GA for ingestion without the usual Entra setup/token/forwarder path described in the post. | **6 Dec 2026** effective GA date in the body | N/S | Browser, mobile, IoT, cross-cloud, serverless, and agent-related telemetry scenarios | Pricing and SKU N/S | Not a post-8 Dec change; an explicit Ignite connection was not established | R14; published 25 Nov 2026. [28] |
| Developer tools | Visual Studio 2026 | December update, version 18.13.0 | December product release documented in release notes. | **8 Dec 2026** | N/S | Visual Studio developers | N/S in the relevant release entry | On the cutoff date, not after it; no explicit Ignite linkage established | R10; release entry dated 8 Dec 2026; page publication N/S. [3] |

**Takeaway:** These are useful release-tracking signals, but only the Fabric rows explicitly establish December GA, and neither supplies an exact transition day. A documentation update on 10 December is not evidence that a feature became GA on 10 December.

## Security, Governance, And Cloud-Specific Timing Clarifications

The **3 December** Microsoft Security roundup explicitly revisits Ignite, while the **8 December** Copilot governance post supplies additional rollout timing. They are valuable follow-ups, but most headline capabilities overlap the excluded Defender, Intune, Purview, Entra, Agent 365, and SharePoint sources. The table therefore records useful **availability and licensing qualifications**, not another set of net-new launches. [25][34]

| Product family | Product | Capability | Short description | Status | Availability date/window | Regions/clouds | Audience | Licensing prerequisites | Official source; publication date |
|---|---|---|---|---|---|---|---|---|---|---|
| Microsoft 365 / governance | Copilot | Compliant web search | Introduces a compliant web-search path with staged commercial and government availability. | **Coming soon / scheduled GA** | Commercial: Q1 2027; GCC/GCC High: Q2 2027 | Commercial, GCC, GCC High; other cloud timing not established here | Regulated commercial and government organizations | Exact entitlement N/S | R6; 8 Dec 2026. [34] |
| Security / compliance | Microsoft Purview | Built-in sensitive information type accuracy improvements | Improves built-in classification accuracy. | Coming soon / rolling out | Jan 2027 | N/S | Compliance administrators | N/S | R6; 8 Dec 2026. [34] |
| Security / compliance | Microsoft Purview DLP | Grounding restrictions by sensitive information type | Applies DLP controls to grounding using sensitive information types. | Public preview, scheduled | Jan 2027 | N/S | Compliance and Copilot administrators | N/S | R6; 8 Dec 2026. [34] |
| Security / compliance | Microsoft Purview DLP | Prompts, files, and links | Extends controls across the specified Copilot interaction inputs. | Public preview, scheduled | Jan 2027 | N/S | Compliance and Copilot administrators | N/S | R6; 8 Dec 2026. [34] |
| Endpoint management | Microsoft Intune | CIS benchmark audit | Provides benchmark-audit capability with explicitly identified sovereign-cloud coverage. | Preview; public/private classification N/S in the cited passage | Preview confirmed by 3 Dec 2026; start date N/S | Commercial, GCC High, DoD; geographic detail N/S | Endpoint/security administrators | Source lists Intune Advanced Analytics or Microsoft 365 E3/E5/E7; further prerequisites N/S | R7; 3 Dec 2026. [25] |

**A material wording conflict:** The 8 December governance post's summary calls compliant web search GA, but its detailed rollout section places commercial and government availability in 2027. The actionable interpretation is **scheduled GA by cloud**, not universal present availability. [34]

**Security Copilot licensing:** The official inclusion page is explicitly tied to Ignite 2025 and says the E5 rollout began on **18 November 2025**. That evidence does not support a new Ignite 2026 E5-inclusion announcement, even though the page also discusses eligible E7 customers. [4]

**Takeaway:** Release stage, rollout window, sovereign-cloud support, and license entitlement must be tracked independently. The government and Purview schedules above are future commitments, not completed December deployments.

## Product Follow-Ups, Industry Evidence, And Remaining Catalogue Gaps

### Collaboration And Developer Roundups: Useful Sources, Unequal Event Linkage

The Teams roundup is a particularly important date trap: it was published **4 December** and updated **7 December**, but covers **October through December**. The material identified does not explicitly connect every feature to Ignite. Its agent-development features also overlap the already-covered Teams developer announcement, so the entire roundup should not be imported as a new Ignite feature list. [7]

By contrast, the **1 December .NET tutorial** explicitly says Microsoft-Decision-1.1 was announced at Ignite and identifies it as GA in Foundry, adding image input alongside text. This is a useful official .NET-team follow-up, but it is evidence about a Foundry model and its application in .NET, **not an announcement of a new .NET runtime or SDK release**. [2]

| Requested area | Additional official evidence identified | Catalogue treatment |
|---|---|---|
| Microsoft Teams | October-December roundup, published 4 Dec and updated 7 Dec; includes collaboration and agent-development material. [7] | Do not presume every monthly feature was announced at Ignite; do not recount the excluded digital-teammate developer features. |
| Exchange Online | No additional qualifying official Ignite product announcement established in the identified material. | No new Exchange Online entry. Do not substitute Exchange Server announcements or third-party session summaries. |
| Visual Studio | Fusion availability is documented separately; Visual Studio's 18.13.0 release is dated 8 Dec. [50][3] | Include the Fusion detail; keep the general December release outside the Ignite catalogue without an event link. |
| .NET | Official 1 Dec tutorial links Microsoft-Decision-1.1 to Ignite and states Foundry GA. [2] | Supporting follow-up, not a new .NET platform release. |
| Power Automate | No additional qualifying official event-linked product announcement established beyond the supplied Power Platform material. | No invented standalone launch or preview-to-GA claim. |
| Power Pages | No additional qualifying dated Ignite announcement established. | Do not equate an adjacent regional or GA post with an Ignite announcement without an event connection. |
| Viva | Government post confirms Viva Insights has arrived; a Viva Glint November newsletter was published 26 Nov. [41][5] | Retain the government availability detail; no further verified Ignite-specific Glint launch established. |
| Windows 365 | November recap published 4 Dec, updated 7 Dec, reiterates DirectStream's Ignite connection. [31] | DirectStream is already covered; the recap does not establish a post-8 Dec change. |
| Azure Virtual Desktop | What's-new page updated 2 Dec lists November availability for context-based redirections, RemoteApp enhancements, and RDP Multipath. [29] | Adjacent official availability evidence; no independent Ignite linkage established for those individual entries. |
| Azure Monitor | Dedicated agent-observability Ignite post, published 17 Nov and updated 28 Nov, includes a multimodal interaction-inspection private preview. [26] | Additional official deep dive; do not recount capabilities already in the excluded Monitor roundup. |
| Microsoft Fabric / Power BI | Power BI's 17 Nov post describes Desktop for Apps public preview, semantic views public preview, and staged Pro/PPU availability language. [35] | Preserve product/edition rollout qualifications; avoid recounting the excluded Fabric November summary. |
| AKS and Azure Container Apps | No additional standalone post-8 Dec GA transition established beyond the already-covered runtime announcements. | In particular, do not upgrade Foundry hosted agents on own AKS to GA from a documentation-update date. |
| Defender, Purview, Entra, Intune | December security/governance follow-ups add confirmation, timing, or cloud/license detail. [25][34] | Use the preceding clarification table; do not duplicate the excluded Ignite feature lists. |

The Power BI edition language deserves particular care: its post says Pro availability is coming in the following weeks and PPU in the months ahead. Those phrases are not exact December GA commitments. [35]

### Industry Solutions: Customer Evidence Is Not A Product Release

The **18 November** financial-services article is official and explicitly connected to Ignite, but its principal content is customer implementation evidence. For example, it describes Moody's federated MCP connector bringing proprietary information into Copilot in Word, Excel, and Teams, without providing a new GA/preview designation, rollout date, regional matrix, or licensing terms for a new Microsoft service. [42]

The same distinction applies to BNY's operational use and completed Treasury negotiation pilot: a completed customer pilot is evidence of an implementation outcome, not general availability of a new Microsoft product. These cases are useful for architecture and adoption decisions, but should not inflate the announcement catalogue. [42]

| Industry | Finding | Implication |
|---|---|---|
| Public sector | Official event-period post provides concrete cloud-specific Office/Copilot availability and future GCC High boundaries. [41] | Include the qualified availability details above. |
| Financial services | Official 18 Nov article documents customer deployments, pilots, and the Moody's integration, rather than a clearly staged new Microsoft product release. [42] | Treat as solution evidence; do not assign an unsupported GA date or license. |
| Healthcare beyond Dragon Copilot | No additional qualifying official Ignite product announcement established in the identified material. | No extra healthcare catalogue entry. |
| Retail | No additional qualifying official Ignite product announcement established in the identified material. | Do not import unrelated retail announcements from other events or periods. |
| Manufacturing | No additional qualifying official product announcement established beyond the excluded factory-floor/sovereign Azure material. | No duplicate manufacturing infrastructure entry. |

**Takeaway:** The strongest incremental industry result is government-cloud availability. The financial-services evidence supports solution design and adoption assessment, but not an additional Microsoft release count.

## Synthesis: What Can Be Acted On Now

The material separates into different decision categories. A product release, a later status confirmation, a future rollout commitment, and a customer implementation story are not interchangeable, even when all mention Ignite.

| Evidence category | Representative material | Release-maturity interpretation | Cloud/region scope | Timing interpretation | Recommended action |
|---|---|---|---|---|---|
| Additional product-specific release detail | GitHub Fusion; Dynamics 365 ERP deep dive | Preserve surface-level beta and offering-level public-preview distinctions. [50][47] | Often N/S | Available by the dated announcement, unless the post says otherwise | Add capability-level entries with explicit unknowns. |
| Sovereign-cloud availability | Government Edit with Copilot | Shipped availability does not prove identical availability for other Copilot features. [41] | Explicit GCC/GCC High/DoD statement for editing; other features differ | Current versus coming-soon boundaries are feature-specific | Validate the exact government tenant and entitlement before rollout. |
| Later official status confirmation | 9 Dec Copilot Studio update | Memory and customer conversation harness are GA; agent accounts remain Frontier. [8] | N/S | Confirms state by 9 Dec, not the date of transition | Update inventory status without inventing a post-8 Dec change event. |
| Future availability commitment | Compliant web search; Purview DLP extensions | Scheduled GA or scheduled public preview | Commercial and government schedules differ | Q1/Q2 2027 or Jan 2027, not December 2026. [34] | Put on a future-release watchlist, not a deployed-feature list. |
| Unverified operational lead | Copilot Code Message center mirror | Claimed GA, not officially verified here | N/S | Claimed progressive rollout from mid-Dec. [51] | Verify MC1587361 in the tenant's official Message center before changing production status. |
| Official industry implementation evidence | Financial-services customer article | Deployment/pilot/integration evidence, not a new release stage. [42] | Customer-specific | Case-study timing, not product availability | Use for solution evaluation, not launch counting. |

The most important tension is **platform maturity versus component maturity**: a GA platform announcement can coexist with ERP public previews, mobile betas, and Frontier agent identities. A second tension is **publication date versus availability date**: December follow-ups often confirm earlier states or announce future rollouts. A third is **commercial availability versus sovereign-cloud availability**, where GCC, GCC High, and DoD have distinct boundaries.

Accordingly, the defensible outcome is an incremental catalogue with explicit unknowns, rather than a larger list assembled by treating every December roundup entry as an Ignite launch. **No exact, officially verified post-8 December preview-to-GA transition is established by the follow-up evidence presented here; Copilot Code is the clearest unverified lead, while the Copilot Studio post provides confirmed current states.** [8][51]

## References

1. *Microsoft Power Pages is now available in Sweden Central and Italy North - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-pages/microsoft-power-pages-is-now-available-in-sweden-central-and-italy-north
2. *Build a .NET decision agent with Microsoft Agent Framework and Foundry - .NET Blog*. https://devblogs.microsoft.com/dotnet/build-a-decisionpowered-dotnet-agent-with-microsoft-agent-framework-and-microsoft-foundry
3. *Visual Studio 2026 release notes | Microsoft Learn*. https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes
4. *Learn about Security Copilot for Microsoft 365 E5 and E7 customers | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
5. *News to Know – Volume 3, Edition 12, November 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_glint_blog/news-to-know-%E2%80%93-volume-3-edition-12-november-2026/4576732
6. *Leading Frontier Transformation together at Microsoft Ignite 2026*. https://partner.microsoft.com/blog/article/microsoft-ignite-2026
7. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftteamsblog/whats-new-in-microsoft-teams--october---december-2026/4572650
8. *Agent memory, MCP apps, and more | What's new in Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-mcp-apps-msagent-cli-and-other-powerful-agent-capabilities-in-microsoft-copilot-studio
9. *Introducing Exchange Online Tenant Outbound Email Limits | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/exchange/introducing-exchange-online-tenant-outbound-email-limits/4372797
10. *Session details*. https://ignite.microsoft.com/en-US/sessions/BRK122
11. *Exchange servers may become unstable after installation of October 2026 Windows updates | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/exchange/exchange-servers-may-become-unstable-after-installation-of-october-2026-windows-/4565382
12. *Latest posts | Azure Container Apps*. https://microsoft.github.io/azure-container-apps
13. *Supported Kubernetes Versions in Azure Kubernetes Service (AKS) - Azure Kubernetes Service | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions
14. *Now generally available: Regional resiliency for Azure Virtual Desktop*. https://techcommunity.microsoft.com/blog/azurevirtualdesktopblog/now-generally-available-regional-resiliency-for-azure-virtual-desktop/4540458
15. *Released: November 2026 Exchange Server Security Updates | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/exchange/released-november-2026-exchange-server-security-updates/4570368
16. *What's New? - Microsoft Fabric | Microsoft Learn*. https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new
17. *What's new in Microsoft Security Copilot? | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security
18. *What's new in Microsoft Intune - Microsoft Intune | Microsoft Learn*. https://learn.microsoft.com/en-us/intune/whats-new
19. *Azure Container Apps Sandboxes, Now Generally Available | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/azure-container-apps-sandboxes-now-generally-available/4559125
20. *A guide to governing local AI agents with Intune | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284
21. *Secure Data at Microsoft Ignite 2026: Plan Your Experience | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-data-at-microsoft-ignite-2026-plan-your-experience/4573071
22. *What's new for MSPs: November 2026 - Microsoft Partner News*. https://techcommunity.microsoft.com/blog/partnernews/whats-new-for-msps-november-2026/4565944
23. *Microsoft Security Copilot: AI-Driven Security Operations at Greater Scale | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/microsoft-security-copilot-ai-driven-security-operations-at-greater-scale/4528912
24. *Plan your Microsoft Ignite 2026 experience | Microsoft Community Hub*. https://techcommunity.microsoft.com/discussions/partner-skilling/plan-your-microsoft-ignite-2026-experience/4573269
25. *What's new in Microsoft Security: December 2026 | Microsoft Security Blog*. https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026
26. *Agent observability in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966
27. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com.mcas.ms/en-us/azure/virtual-desktop/whats-new
28. *Azure Monitor Ingestion ID for OpenTelemetry is now generally available | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/azure-monitor-ingestion-id-for-opentelemetry-is-now-generally-available/4576683
29. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
30. *Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry
31. *What’s new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779?WT.mc_id=MVP_381754
32. *Tag:"azure managed grafana" | Microsoft Community Hub*. https://techcommunity.microsoft.com/tag/azure%20managed%20grafana
33. *Microsoft Ignite 2026: Building Windows for the next era of work | Windows Experience Blog*. https://news.microsoft.com/source/2026/11/19/as-ai-agents-take-on-more-work-microsoft-makes-windows-more-secure
34. *Secure and govern Microsoft Copilot and Cowork: Ignite 2026 updates | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/secure-and-govern-microsoft-copilot-and-cowork-ignite-2026-updates/4580096
35. *Power BI at Ignite: Building on the momentum | Microsoft Fabric Community*. https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Power-BI-at-Ignite-Building-on-the-momentum/ba-p/5422974
36. *Tag:"azure container apps" | Microsoft Community Hub*. https://techcommunity.microsoft.com/tag/azure%20container%20apps?messages.widget.messagelistfornodebyrecentactivitywidget-tab-main-messages-list-for-tag-widget-0=newest
37. *Microsoft for Financial Services | Microsoft AI*. https://www.microsoft.com/en-us/industry/financial-services
38. *Overview - Healthcare agent service | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/health-bot/overview
39. *Foundry hosted agents: run coding harnesses like OpenCode and Pi | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/coding-harnesses-hosted-agents
40. *Microsoft Ignite 2026 Recap: Celebrating Community, Connection, and the Power of Learning Together | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-ignite-2026-recap-celebrating-community-connection-and-the-power-of-le/4576748
41. *Mission Forward: Take another look at Copilot for Government | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/publicsectorblog/mission-forward-take-another-look-at-copilot-for-government/4574881
42. *AI in banking, insurance, & capital markets: Trusted AI | The Microsoft Cloud Blog*. https://www.microsoft.com/en-us/microsoft-cloud/blog/financial-services/2026/11/18/ai-in-banking-insurance-capital-markets
43. *Hosted agents in Foundry Agent Service - Microsoft Foundry | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents
44. *How IgniteData is bringing trusted automation to clinical trial data | Microsoft Bay Area Blog*. https://blogs.microsoft.com/bayarea/2026/11/06/how-ignitedata-is-bringing-trusted-automation-to-clinical-trial-data
45. *Microsoft 365 Government - GCC High deployments - Microsoft Teams | Microsoft Learn*. https://learn.microsoft.com/th-th/microsoftteams/plan-for-government-gcc-high
46. *Reimagining retail with Dynamics 365 and AI Agents*. https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2026/01/08/agentic-ai-in-retail-how-dynamics-365-powers-commerce-anywhere
47. *Dynamics 365 ERP with Work IQ and business skills*. https://www.microsoft.com/en-us/dynamics-365/blog/it-professional/2026/11/19/unlock-new-possibilities-for-dynamics-365-erp-with-work-iq-and-business-skills
48. *Microsoft Copilot Roadmap | Microsoft 365*. https://www.microsoft.com/en-us/microsoft-365/roadmap
49. *Ignite 2026 Digest | EighTwOne (821)*. https://eightwone.com/2026/11/25/ignite-2026-digest
50. *GitHub Copilot Fusion updates: more availability, benchmarks, and models - GitHub Changelog*. https://github.blog/changelog/2026-11-17-github-copilot-fusion-updates-more-availability-benchmarks-and-models
51. *MC1587361 - Microsoft Copilot Code is now rolling out | Microsoft 365 Message Center Archive*. https://mc.merill.net/message/MC1587361
52. *Copilot Roadmap — What Shipped · Analytics Hub*. https://microsoft.github.io/Analytics-Hub/community/roadmap-digest
53. *Microsoft Ignite 2026 Announcements: Complete Guide for Power Platform Teams*. https://powerplatformengineer.com/microsoft-ignite-2026-announcements-guide
54. *Build and manage business processes with Microsoft Copilot Studio | Microsoft Copilot Blog*. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-and-manage-business-processes-with-microsoft-copilot-studio/
55. *Secure the data that fuels AI with Microsoft Purview | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266
56. *What's new in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/AzureObservabilityBlog/whats-new-in-azure-monitor-at-ignite-2026/4573974
57. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
