# Ignite 2026: Additional Announcements and December Availability

## Executive Summary

- **Governance Details Add Useful Deltas**: The ARM MCP product post documents deployment validation, cost tools and experimental Skills; Machine Configuration adds public-preview baseline remediation. These are more specific than the broad governance announcements already in your source set. -> Add the capability-level entries below, rather than counting the umbrella announcements again. [20][19]
- **PostgreSQL Provides The Clearest Additional GA Items**: The dedicated PostgreSQL post identifies Ultra Disk, SSD v2 storage autogrow, Chaos Studio zone-down testing and network migration as GA. -> Separate these deployable capabilities from PostgreSQL 19 and backup previews. [25]
- **SAP Availability Is Not Uniform**: Mv4 Medium Memory is GA, CXL-enabled Mv4 is private preview, Mbv4 is public preview, and Azure Workload Center for SAP is limited preview. -> Do not assign one availability label to the SAP announcement package. [22][10][21]
- **A Preview Has Explicit Cost Terms**: Azure Workload Center for SAP has no additional product licensing fee during limited preview, but underlying infrastructure remains chargeable. -> Treat the preview as an operational evaluation, not a zero-cost deployment. [21]
- **Post-Event Publication Does Not Establish Ignite Attribution**: The official Teams October-December roundup was published on **4 December 2026**, but does not establish which listed features were announced at Ignite. -> Retain it as a follow-up source, not a batch of additional Ignite launches. [17]
- **No Verified Post-7-December Transition**: No additional preview-to-GA transition after **7 December 2026** was established in the official material available for this catalogue. A 7 December third-party claim about HorizonDB Terraform support remains unverified on an official announcement page. -> Keep it out of the confirmed status-change ledger. [35][34]
- **Priority-Product Gaps Remain Explicit**: Additional sources were found for Intune, Viva Glint, Exchange and financial services, but those sources do not establish additional qualifying Ignite product launches. -> Do not fill those gaps with older releases, excluded headline announcements or industry commentary. [36][9][16][18]

**Scope and reading guide.** This is an incremental catalogue, not a replacement for your already-covered sources. It omits repeat headline announcements and distinguishes confirmed capability details from follow-up sources that lack Ignite attribution. **NS** means the cited announcement does not state the requested fact; it does not mean that the capability has no requirements or regional restrictions. Each catalogue table inherits the product family, product, official source URL and publication date stated immediately above it.

## 1. Azure Governance: Additional Operational Capabilities

### Azure Resource Manager MCP: Deployment, Cost And Experimental Skills

**Product family:** Azure governance and management. **Product:** Azure Resource Manager MCP server. **Official source:** https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/what%E2%80%99s-new-in-the-azure-resource-manager-mcp-server-at-ignite-2026/4571824

**Publication date:** The page displays **13 November 2026**; its publication metadata says **12 November 2026**. It explicitly presents these changes as Ignite 2026 announcements, so it qualifies for your pre-event exception. [20]

The broad ability to create and manage Azure resources is not counted again. The incremental entries are the named operational tools and the experimental Skills interface documented in this product-level post. [20]

| Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites |
|---|---|---|---|---|---|---|
| Resource actions and authoritative resource reads | `execute_resource_action` supports operations such as start/restart and provider-specific POST actions; `get_resource` retrieves current ARM resource state. | GA/public-preview classification NS | Presented as an Ignite update; exact rollout date NS | NS | Azure resource operators and MCP client developers | NS |
| Deployment planning and execution tools | Adds `whatif_deployment`, `create_deployment`, `get_deployment_status` and `cancel_deployment`; the post also describes integration with Bicep MCP. | GA/public-preview classification NS | Presented as an Ignite update; exact rollout date NS | NS | Infrastructure deployment and platform teams | NS |
| Cost-analysis and pricing tools | Adds Azure cost queries, AKS cost queries, retail-price retrieval and asynchronous price-sheet download/status tools. | GA/public-preview classification NS | Presented as an Ignite update; exact rollout date NS | NS | Cloud operations and cost-management teams | NS |
| Skills toolset | Returns workflow guidance through `SKILL.md`, including cost optimization, policy, inventory and deployment workflows. Requires explicit opt-in using `x-mcp-toolset: Skills`. | **Experimental**; not enabled by default; not described as GA or public preview | Available for opt-in in the announcement; exact first-availability date NS | NS | Developers building MCP-assisted Azure workflows | NS |

Sources: resource actions and reads [20]; deployment tools [20]; cost tools [20]; experimental Skills and opt-in [20].

**Catalogue implication:** The deployment and cost tools are concrete additions, but the source does not supply a release-stage label for them. Preserve that distinction instead of promoting the entire MCP expansion to GA.

### Machine Configuration: Remediation Beyond Baseline Auditing

**Product family:** Azure governance and management. **Product:** Azure Machine Configuration. **Official source:** https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/machine-configuration--ignite-2026/4573872

**Publication date:** **16 November 2026**, updated **17 November 2026**. The explicit Ignite title qualifies it for your pre-event exception. [19]

| Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites |
|---|---|---|---|---|---|---|
| Centralized hub and guided enablement | A portal hub brings together fleet posture and enrollment; Get Started and Enablement experiences help deploy prerequisites and assign policies at the selected scope. | Release-stage label NS | Ignite post; updated 17 November 2026 | NS | Administrators of Azure VMs and Azure Arc-enabled servers | Feature-specific prerequisites NS |
| Baseline remediation | Corrects drift for supported settings while continuing to report audit-only settings; covers Azure Security Baseline for Windows/Linux and CIS Linux scenarios described in the post. | **Public preview** | Announced in the Ignite post; exact rollout day NS | NS | Security-baseline and server-management teams | Feature-specific prerequisites NS |
| CIS Windows Server baseline auditing | Adds the Windows Server CIS auditing scenario described in the product post. | Audit mode; GA/preview label NS | Ignite post; exact rollout day NS | NS | Windows Server compliance administrators | NS |
| STIG Linux Workloads baseline | Adds audit and remediation coverage for the STIG Linux Workloads baseline. | GA/preview label NS | Ignite post; exact rollout day NS | NS | Linux administrators managing STIG requirements | NS |

Sources: hub and enablement [19]; remediation [19]; CIS and STIG baseline coverage [19]. Your already-covered Arc post states that Machine Configuration charges apply to Arc-enabled servers; that is cost context, not a new licensing announcement. [29]

**Deduplication result:** Inventory, multicloud enrollment and Windows recovery functionality are not repeated here because your excluded Arc roundup already covers those areas. The useful distinction is between baseline **auditing** and the additional **remediation** behavior. [29][19]

## 2. PostgreSQL: Additional GA, Preview And Pricing Entries

**Product family:** Azure databases. **Product:** Azure Database for PostgreSQL flexible server, except where elastic clusters are explicitly identified. **Official source:** https://techcommunity.microsoft.com/blog/adforpostgresql/more-power-more-resilience-better-value-azure-database-for-postgresql-at-ignite-/4573613

**Publication date:** **17 November 2026**, updated **18 November 2026**. [25]

These are granular entries from the dedicated PostgreSQL post. The catalogue does not re-count the broader HorizonDB announcement, Burstable v2 headline or already-covered AMD confidential-compute announcement. The excluded database overview and Book of News already cover those broader items. [42][27]

| Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites |
|---|---|---|---|---|---|---|
| Diskless Intel/AMD v5 and v6 compute options | New lower-priced options without temporary disks; the post distinguishes workloads that do not need temporary storage from those that benefit from it. | **Pricing/configuration option**; GA/preview label NS | Announced 17 November; exact rollout day NS | NS | Database teams selecting compute/storage configurations | NS |
| Intel/AMD v7 compute | Planned larger compute configurations for PostgreSQL workloads. | **Coming soon** | "Next few weeks" from the announcement; no firm December date | NS | Teams planning larger database deployments | NS |
| Ultra Disk support | Adds the Ultra Disk storage option for demanding PostgreSQL I/O workloads. | **GA** | GA in the 17 November announcement; exact first-availability day NS | NS | I/O-intensive database operators | NS |
| SSD v2 storage autogrow | Automatically expands storage when the documented threshold is reached. | **GA** | GA in the 17 November announcement | NS | Database operations teams | NS |
| Immutable point-in-time recovery backups | Protects recovery points from modification or deletion during their retention period, including after server deletion. | **Preview**; public/private not specified | Preview in the 17 November announcement | NS | Backup, recovery and ransomware-resilience teams | NS |
| Daily long-term backups | Physical-snapshot-based daily long-term retention; the post describes retention up to 10 years. | **Preview**; public/private not specified | Preview in the 17 November announcement | NS | Database backup and retention administrators | NS |
| Chaos Studio zone-down scenario | Tests application recovery by triggering failover on healthy high-availability PostgreSQL servers. | **GA** | GA in the 17 November announcement | NS | Reliability and disaster-recovery teams | NS; the scenario applies to the described HA configuration |
| Cross-subscription read replicas | Supports replicas in a separate subscription for isolation and disaster-recovery arrangements. | Described as **available**; GA/preview label NS | Available in the announcement; exact rollout day NS | NS | Database platform and disaster-recovery teams | NS |
| PostgreSQL 19 | Preview of PostgreSQL 19, including the extension support described in the post and eligible major-version upgrades without dump/restore. | **Preview**; public/private not specified | Preview in the 17 November announcement | **East Asia** | PostgreSQL developers and database administrators evaluating version 19 | NS |
| Citus change data capture | Makes distributed-table changes available to downstream consumers through the elastic-cluster CDC capability. | **Preview**; public/private not specified | Preview in the 17 November announcement | NS | Elastic-cluster and data-integration teams | NS |
| VNet-integrated server migration to private endpoints | Provides migration from VNet-integrated networking to private-endpoint networking. | **GA** | GA in the 17 November announcement | NS | Database networking and platform teams | NS |

Sources: diskless pricing/configuration and v7 timing [25]; Ultra Disk and autogrow [25]; backup previews [25]; Chaos Studio and replicas [25]; PostgreSQL 19 and extensions [25]; CDC and network migration [25].

**Deployment implication:** The storage and network GA entries can be tracked separately from engine-version, backup and CDC previews. The phrase "next few weeks" is not a confirmed December GA commitment and should not be converted into one.

## 3. SAP Infrastructure And Workload Operations

### Mv4 And Mbv4: Three Distinct Availability Stages

**Product family:** Azure infrastructure for SAP and data-intensive workloads. **Products:** Azure Mv4 and Mbv4 virtual machines. **Official source:** https://techcommunity.microsoft.com/blog/sapapplications/azure-mv4-at-ignite-2026-advancing-performance-scalability-and-tco-with-cxl/4573907

**Publication date:** **17 November 2026**. The companion SAP Ignite roundup supplies the explicit Mbv4 public-preview label. [22][10]

| Product | Capability | Short description | Status | Availability date | Regions | Audience | Licensing prerequisites |
|---|---|---|---|---|---|---|---|
| Mv4 | CXL-enabled memory configurations | Combines DRAM and CXL memory for large-memory workloads without requiring application changes, as described in the post. | **Private preview** | Announced at Ignite on 17 November; access date NS | NS | SAP HANA, memory-intensive SQL and real-time analytics teams | NS; the post discusses per-core licensing efficiency, not a new software entitlement |
| Mbv4 | Storage-optimized VM configurations | Targets storage-intensive SQL Server, Epic and other data-intensive workloads. | **Public preview** | Announced in the Ignite package; exact access date NS | NS | Storage-intensive enterprise application teams | NS |
| Mv4 Medium Memory | Medium Memory configurations | Configurations with up to 4 TB memory and 256 vCPUs for workloads including SAP HANA and S/4HANA. | **GA** | GA in the 17 November announcement | NS | SAP HANA and S/4HANA infrastructure teams | NS |

Sources: CXL architecture, audience and private preview [22]; Mbv4 workload positioning [22] and public-preview status [10]; Medium Memory specifications and GA [22].

**Procurement implication:** The hardware family name is not a readiness label. Medium Memory deployment, Mbv4 preview evaluation and CXL private-preview access are separate decisions.

### Azure Workload Center For SAP: Limited Preview With Explicit Regions

**Product family:** Azure workload management. **Product:** Microsoft Azure Workload Center for SAP, including the Azure Copilot Run SAP agent. **Official source URL:** https://aka.ms/workloadcenterforsap-blog

**Publication date:** **17 November 2026**, updated the same day. The URL above is Microsoft's official announcement shortlink. [21]

**Shared availability and prerequisites for the following entries:** **Limited preview**; the source does not classify it as public or private preview. The preview is available in **Australia East, Central US, East US, East US 2, Germany West Central, Italy North, Japan East, Korea Central, North Europe, South Central US and West Europe**. There is **no additional product licensing fee during limited preview**; underlying infrastructure is charged. [21]

| Capability | Short description | Status | Availability date and regions | Audience | Licensing prerequisites |
|---|---|---|---|---|---|
| Workload Virtual Instance and onboarding | Represents an SAP system as a logical collection of components, Azure resources and SAP metadata. Onboarding includes the Java, disaster-recovery, Web Dispatcher and HANA scale-out scenarios listed in the post. | Limited preview | 17 November announcement; shared 11-region list above | SAP-on-Azure platform and operations teams | Shared preview terms above |
| Configuration validation | Adds configuration checks, templates, consolidated results, recommended fixes and agent-assisted guidance/scripts. | Limited preview | Same preview availability and regions | SAP configuration and compliance teams | Shared preview terms above |
| Health and observability | Combines workload, component and infrastructure health with alerts, timelines, dependency views and an AI health summary. Application signals are optional where described. | Limited preview | Same preview availability and regions | SAP operations and reliability teams | Shared preview terms above |
| Agent-assisted operations and impact analysis | The Run SAP agent analyzes conditions and generates recommendations or scripts; operators control when and where changes run. Initial impact analysis focuses on VMs. | Limited preview | Same preview availability and regions | Operators of mission-critical SAP systems on Azure | Shared preview terms above |

Sources: workload representation and onboarding [21]; configuration validation [21]; health and observability [21]; agent control and impact analysis [21].

**Operational implication:** This is an evaluation-stage workload-management product, not a blanket announcement of autonomous SAP operations. Its user-controlled execution model and explicit preview geography are material catalogue fields.

## 4. App Service: A Qualifying Ignite Capability, Not The Whole Roundup

**Product family:** Azure application platform. **Product:** Azure App Service. **Capability:** Managed geo-redundancy.

**Official source:** https://techcommunity.microsoft.com/blog/appsonazureblog/app-service-ignite-2026-updates/4572673

**Publication date:** The page displays **17 November 2026**; publication metadata says **11 November 2026**. Its explicit Ignite framing makes it eligible under your exception, but the date discrepancy should remain visible. [24]

| Required field | Catalogue value |
|---|---|
| Short description | Managed regional replicas with content/configuration synchronization, health-based routing and active-active or active-passive arrangements |
| Status | **Public preview** |
| Availability date | Presented in the Ignite roundup; exact first-availability date NS |
| Regions | NS in the roundup |
| Audience | App Service teams requiring multi-region application resilience |
| Licensing prerequisites | NS in the roundup |

The geo-redundancy capability and public-preview label are explicit in the product post. [24]

The roundup also discusses runtime, operating-system, development-tool and management improvements. Several link to earlier announcements, so they are not automatically additional Ignite launches simply because they appear in this roundup. [24]

**Catalogue implication:** Keep geo-redundancy as the specific qualifying entry. Do not convert the entire App Service recap into net-new November 17 announcements.

## 5. Post-Event Follow-Ups And Priority-Product Coverage

The following sources add useful coverage without supporting an additional confirmed Ignite announcement row. Their publication dates, attribution and release-stage evidence differ materially.

| Area | Official follow-up or source finding | Catalogue treatment |
|---|---|---|
| **Microsoft Teams** | Official October-December roundup, published **4 December 2026**. It covers messaging, meetings, events, calling, security, workflows and agents, but does not establish which features originated at Ignite. | Retain as an official follow-up source; do not count the entire feature list as Ignite launches or infer individual transition dates. [17] |
| **Intune** | "Intune's journey to faster device management," published **18 November 2026**, links Ignite session BRK328 and discusses enrollment, push, compliance, reporting and inventory improvements. | Event-related product detail, but not a reliable per-feature new-announcement/status ledger. [36] |
| **Intune Learn updates** | The retrieved what's-new page has a November 2026 service-release 2611 section, including attended Remote Help device diagnostics. | No additional December Ignite transition established by that page. [26] |
| **Viva Glint** | November newsletter published **26 November 2026** includes permissions/control information. | No qualifying additional Ignite launch established; do not infer an Ignite release from newsletter timing. [9] |
| **Exchange** | The official OAuth article found is dated **9 November 2026**, without an established Ignite announcement link. | Excluded by the date/attribution rule; it is not a new Exchange Online Ignite announcement. [16] |
| **Security Copilot** | The retrieved Learn what's-new page was last updated **17 April 2026**. The inclusion/licensing page retrieved was last updated **19 June 2026** and references Ignite 2025. | Neither establishes a new Ignite 2026 capability or December 2026 licensing transition. [31][30] |
| **Financial services** | Official industry article published **18 November 2026**, with Ignite session references. | Relevant industry context, but not a separately dated product release with status, region and licensing details. [18] |

**Takeaway:** These are worthwhile source additions, but publication timing alone is insufficient to turn them into new Ignite announcements.

### Explicit Disposition Of The Remaining Requested Areas

| Requested product or industry | Result within this incremental catalogue |
|---|---|
| Power Automate | No additional qualifying product-team Ignite announcement established. The inline-view/Flowchart/Flow Map material in the supplied Power Platform source is already covered and is not repeated. [41] |
| Power Pages | No additional qualifying, officially verified announcement established beyond the supplied coverage. |
| Copilot Studio | No additional qualifying official follow-up established that supports a new row with its own status/date. |
| Purview | No additional verified capability or December transition established outside the supplied coverage. |
| Windows 365 | No additional verified capability or December transition established outside the supplied coverage. |
| Azure Virtual Desktop | No additional qualifying official Ignite announcement established. |
| Microsoft Fabric | No additional capability safely separated from the supplied Fabric summaries. The supplementary Power BI post is useful for timing and licensing context, not a fresh headline count. [23] |
| Azure Monitor | No additional verified capability or status transition established outside the supplied product roundup. |
| Azure Kubernetes Service | No additional verified capability or status transition established outside the supplied AKS coverage; ARM MCP's AKS cost-query tool is catalogued separately above. [20] |
| Azure Container Apps | No additional verified capability or status transition established outside the supplied product roundup. |
| Visual Studio and .NET | No additional qualifying official Ignite follow-up established. Earlier runtime/tool releases are not treated as new Ignite releases solely because a recap mentions them. |
| Viva beyond the already-covered Engage post | Glint follow-up found, but no additional qualifying Ignite launch established. [9] |
| Microsoft Defender and Entra | No additional verified capability or December transition established outside the supplied security and Entra coverage. |
| Licensing and pricing | Additional concrete entries are the PostgreSQL diskless pricing/configuration option and Workload Center for SAP preview cost terms. [25][21] |
| Healthcare beyond Dragon Copilot | Mbv4's stated Epic workload positioning is included above; no separate healthcare service launch established. [22] |
| Manufacturing | SAP infrastructure and operations entries are applicable workload announcements; no separate manufacturing-specific product launch established. |
| Retail | No additional qualifying official industry-product announcement established. |
| Financial services | Official industry follow-up found, but no separately specified product launch established. [18] |
| Public sector, GCC and GCC High | No additional verified rollout established beyond the supplied coverage, including the already-covered GCC Copilot Cowork announcement. No additional GCC High transition is confirmed here. |

These are **unconfirmed additions**, not assertions that Microsoft made no announcements in those areas. They should remain gaps rather than being populated with speculative or duplicate entries.

## 6. December Availability And Status-Change Ledger

**As of 8 December 2026, this catalogue has no additional officially verified status change after 7 December 2026.** The following findings explain the potentially misleading December signals and the outstanding watchlist.

| Item | Evidence and date | Status assessment | Action |
|---|---|---|---|
| HorizonDB native Terraform support | A third-party page published **7 December 2026** claims GA in December and support through the native `azurerm` provider. It links an official shortlink, but an official announcement confirming that claim was not established here. | **Not officially verified.** Also dated on, not after, the requested cutoff. [35] | Keep outside the confirmed catalogue pending an official release announcement. |
| HorizonDB Terraform documentation | The official ARM template page includes Terraform **AzAPI** resource definitions and was last updated **6 April 2026**. | Does **not** by itself verify December GA of native `azurerm` support; AzAPI and native-provider support are different evidence. [34] | Do not use the template page as a substitute for the missing GA confirmation. |
| Teams default-domain outbound messaging limits | The **4 December** Teams roundup describes a December change concerning outbound external messaging using the default MOERA domain. | December commitment, but no exact day or established Ignite attribution. Not a verified Ignite preview-to-GA transition. [17] | Track separately as an operational rollout, not an additional Ignite launch. |
| PostgreSQL Intel/AMD v7 | Ignite post says "next few weeks." | **Coming soon**, not a confirmed December GA date. [25] | Preserve the original timing qualifier. |
| Power BI licensing expansion | Supplementary Power BI material describes Pro availability in coming weeks and PPU availability in the months ahead for the capability discussed there. | No firm December date established. [23] | Do not replace relative timing with a December commitment. |
| GCC/GCC High, roadmap and Message center | No additional officially verified feature-level transition after 7 December was established for the qualifying incremental items. | **Not publicly confirmed in the material supporting this catalogue.** | Leave the status unchanged rather than inferring rollout from a recap or third-party mirror. |

**Status implication:** An announcement date, article update date and availability-transition date are different fields. In particular, a December article cannot establish a December launch when the release-stage evidence points elsewhere or is missing.

A separate third-party Ignite digest mentions future Exchange Server security-update and EMS changes. Those are not verified here on an official product announcement, concern **Exchange Server rather than Exchange Online**, and are therefore excluded from the confirmed catalogue. [37]

## 7. Synthesis: Readiness, Geography And Cost Drive Different Decisions

| Announcement group | Mechanism | Readiness evidence | Geographic evidence | Licensing/cost evidence | Appropriate decision |
|---|---|---|---|---|---|
| ARM MCP additions | Tools for deployment, resource actions and cost analysis; optional workflow Skills | Skills explicitly experimental; other tool release-stage labels NS | NS | NS | Evaluate individual tools; do not assign one blanket maturity label. [20] |
| Machine Configuration | Policy-driven assessment and correction of supported settings | Baseline remediation explicitly public preview | NS in the product post | Arc-enabled server charges identified in the covered Arc material | Pilot remediation separately from established auditing. [19][29] |
| PostgreSQL additions | Storage, backup, networking, engine and CDC capabilities | Mixed GA, preview, available and coming-soon labels | PostgreSQL 19 preview explicitly East Asia; most other entries NS | Diskless price/configuration distinction; detailed prerequisites NS | Build separate deployment and evaluation workstreams. [25] |
| SAP virtual machines | Memory and storage infrastructure configurations | GA, public preview and private preview across different configurations | NS in the cited posts | No new software entitlement specified | Select the specific configuration before evaluating readiness. [22][10] |
| Workload Center for SAP | Workload representation, validation, observability and agent-assisted operations | Limited preview | Explicit 11-region list | No additional product licensing fee during preview; infrastructure charged | Evaluate within the listed regions and preview terms. [21] |
| Teams follow-up | Cross-product monthly feature roundup | Publication does not establish individual Ignite transitions | No additional GCC/GCC High conclusion supported | Capability-specific rather than one common entitlement | Use as follow-up coverage, not as a net-new Ignite release list. [17] |

The SAP material illustrates why product-level cataloguing matters. The same event package contains deployable Medium Memory VMs, preview hardware configurations and a limited-preview operations product. Those differences affect procurement, evaluation access and operational planning more than the common Ignite branding does. [22][10][21]

Machine Configuration and ARM MCP expose a different contrast. Remediation is a specifically labelled public preview, while ARM MCP Skills are experimental and opt-in. Treating both as generic "agentic operations" would erase a material difference in maturity and control. [19][20]

**Bottom line:** The strongest additions are the capability-level Azure governance, PostgreSQL, SAP and App Service entries above. The principal remaining uncertainty is not the existence of more recap pages; it is whether those pages establish a genuinely additional Ignite announcement, an explicit release stage, and a dated availability change.

## References

### Additional Official Announcement Sources

1. **Azure Resource Manager MCP server at Ignite 2026** - displays 13 November 2026; publication metadata 12 November 2026. https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/what%E2%80%99s-new-in-the-azure-resource-manager-mcp-server-at-ignite-2026/4571824
2. **Machine Configuration @ Ignite 2026** - 16 November 2026; updated 17 November. https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/machine-configuration--ignite-2026/4573872
3. **Azure Database for PostgreSQL at Ignite 2026** - 17 November 2026; updated 18 November. https://techcommunity.microsoft.com/blog/adforpostgresql/more-power-more-resilience-better-value-azure-database-for-postgresql-at-ignite-/4573613
4. **Azure Mv4 at Ignite 2026** - 17 November 2026. https://techcommunity.microsoft.com/blog/sapapplications/azure-mv4-at-ignite-2026-advancing-performance-scalability-and-tco-with-cxl/4573907
5. **Microsoft and SAP at Ignite 2026** - 17 November 2026; updated 18 November. https://techcommunity.microsoft.com/blog/SAPApplications/microsoft-and-sap-at-ignite-2026-connecting-sap-customers-to-ai-agents-data-and-/4573931
6. **Azure Workload Center for SAP limited preview** - 17 November 2026. Official announcement shortlink: https://aka.ms/workloadcenterforsap-blog
7. **App Service Ignite 2026 updates** - displays 17 November 2026; publication metadata 11 November. https://techcommunity.microsoft.com/blog/appsonazureblog/app-service-ignite-2026-updates/4572673

### Official Follow-Up And Availability Sources

8. **What's new in Microsoft Teams: October-December 2026** - 4 December 2026. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
9. **Intune's journey to faster device management** - 18 November 2026. https://techcommunity.microsoft.com/blog/microsoftintuneblog/intune%E2%80%99s-journey-to-faster-device-management/4574234
10. **What's new in Microsoft Intune** - rolling documentation; November 2026 service-release section used. https://learn.microsoft.com/en-us/intune/whats-new
11. **Viva Glint: News to know, November 2026** - 26 November 2026. https://techcommunity.microsoft.com/blog/viva_glint_blog/news-to-know-%E2%80%93-volume-3-edition-12-november-2026/4576732
12. **OAuth authentication for on-premises Exchange** - 9 November 2026; excluded from the announcement catalogue. https://techcommunity.microsoft.com/t5/exchange-team-blog/now-available-oauth-authentication-for-on-premises-exchange/ba-p/4571777
13. **Security Copilot what's new** - retrieved page last updated 17 April 2026. https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security
14. **Security Copilot inclusion** - retrieved page last updated 19 June 2026. https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
15. **AI in banking, insurance and capital markets** - 18 November 2026. https://www.microsoft.com/en-us/microsoft-cloud/blog/financial-services/2026/11/18/ai-in-banking-insurance-capital-markets/
16. **HorizonDB cluster ARM/Bicep/Terraform reference** - last updated 6 April 2026. https://learn.microsoft.com/en-us/azure/templates/microsoft.horizondb/clusters

### Covered Baselines Used Only For Deduplication

17. **Azure Arc portal updates at Ignite 2026** - 1 December 2026. https://techcommunity.microsoft.com/blog/azurearcblog/from-visibility-to-action-azure-arc-portal-updates-at-ignite-2026/4578065
18. **What's new in databases at Microsoft Ignite 2026** - 17 November 2026. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
19. **Ignite 2026 Book of News** - event baseline only; no catalogue entries sourced solely from it. https://news.microsoft.com/events/ignite/2026/book-of-news/
20. **Power Platform at Ignite** - 18 November 2026; used only to avoid re-counting Power Automate material. https://www.microsoft.com/en-us/power-platform/blog/2026/11/18/turn-ai-ambition-into-real-business-value-with-power-platform/

### Unverified Third-Party Watchlist Sources

21. **HorizonDB Terraform GA claim** - 7 December 2026; **not an official Microsoft domain**. https://msmessagecenter.com/AZ578291/
22. **Ignite 2026 digest** - 25 November 2026; **third-party source**, not confirmation of Exchange product status. https://eightwone.com/2026/11/25/ignite-2026-digest/

## References

1. *What's new in Copilot Studio - Microsoft Copilot Studio | Microsoft Learn*. https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new?accept=text/markdown
2. *What's new in the Copilot Studio guidance hub - Microsoft Copilot Studio | Microsoft Learn*. https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/whats-new
3. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
4. *What’s new in Power Platform: October/November 2026 feature update - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/power-apps/whats-new-in-power-platform-october-2026-feature-update
5. *Ignite 2026: What's new in Microsoft Sentinel | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftsentinelblog/ignite-2026-whats-new-in-microsoft-sentinel/4571174
6. *Ignite 2026: What's new in Microsoft Defender & Sentinel | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975
7. *What's new in Microsoft Foundry | Ignite 2026 | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/?WT_mc_id=AZ-MVP-5004796
8. *Azure Catalyst at Ignite 2026: Unified, agent-led modernization*. https://techcommunity.microsoft.com/blog/AppsonAzureBlog/azure-catalyst-one-connected-agent-led-modernization-experience-across-apps-data/4573988
9. *News to Know – Volume 3, Edition 12, November 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_glint_blog/news-to-know-%E2%80%93-volume-3-edition-12-november-2026/4576732
10. *Microsoft and SAP at Ignite 2026: Connecting SAP customers to AI agents, data, and security | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/SAPApplications/microsoft-and-sap-at-ignite-2026-connecting-sap-customers-to-ai-agents-data-and-/4573931
11. *What's new in Azure Container Apps at Ignite'26 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-container-apps-at-ignite26/4573042
12. *Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI | Microsoft Azure Blog*. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai
13. *What's new in Microsoft Agent 365: Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753
14. *What's new in Microsoft Security: December 2026 | Microsoft Security Blog*. https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026
15. *What's new in Foundry Agent Service at Ignite 2026 | Microsoft Foundry Blog*. https://devblogs.microsoft.com/foundry/whats-new-in-foundry-agent-service-at-ignite-2026/?output=1
16. *Now available: OAuth authentication for on-premises Exchange mailbox migrations to Microsoft 365 | Microsoft Community Hub*. https://techcommunity.microsoft.com/t5/exchange-team-blog/now-available-oauth-authentication-for-on-premises-exchange/ba-p/4571777
17. *What's New in Microsoft Teams | October - December 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/MicrosoftTeamsBlog/whats-new-in-microsoft-teams--october---december-2026/4572650
18. *AI in banking, insurance, & capital markets: Trusted AI | The Microsoft Cloud Blog*. https://www.microsoft.com/en-us/microsoft-cloud/blog/financial-services/2026/11/18/ai-in-banking-insurance-capital-markets/
19. *Machine Configuration @ Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/machine-configuration--ignite-2026/4573872
20. *What’s new in the Azure Resource Manager MCP server at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuregovernanceandmanagementblog/what%E2%80%99s-new-in-the-azure-resource-manager-mcp-server-at-ignite-2026/4571824
21. *Announcing Limited Preview of Microsoft Azure Workload Center for SAP | Microsoft Community Hub*. https://aka.ms/workloadcenterforsap-blog
22. *Azure Mv4 at Ignite 2026: Advancing Performance, Scalability, and TCO with CXL | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/sapapplications/azure-mv4-at-ignite-2026-advancing-performance-scalability-and-tco-with-cxl/4573907
23. *Power BI at Ignite: Building on the momentum | Microsoft Fabric Community*. https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Power-BI-at-Ignite-Building-on-the-momentum/ba-p/5422974
24. *Azure App Service Ignite 2026: New Features and Updates*. https://techcommunity.microsoft.com/blog/appsonazureblog/app-service-ignite-2026-updates/4572673
25. *More power, more resilience, better value: Azure Database for PostgreSQL at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/adforpostgresql/more-power-more-resilience-better-value-azure-database-for-postgresql-at-ignite-/4573613
26. *What's new in Microsoft Intune - Microsoft Intune | Microsoft Learn*. https://learn.microsoft.com/en-us/intune/whats-new
27. *Microsoft Ignite 2026 | Book of News*. https://news.microsoft.com/events/ignite/2026/book-of-news/
28. *Agentic Operations on Azure: What’s New at Ignite 2026*. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/advancing-agentic-operations-on-azure-at-ignite-2026/4573831
29. *From Visibility to Action: Azure Arc Portal Updates at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurearcblog/from-visibility-to-action-azure-arc-portal-updates-at-ignite-2026/4578065
30. *Learn about Security Copilot for Microsoft 365 E5 and E7 customers | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
31. *What's new in Microsoft Security Copilot? | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/security/whats-new-copilot-security
32. *What's new in Viva Insights | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_insights_blog/whats-new-in-viva-insights/4534579
33. *Microsoft Copilot Roadmap | Microsoft 365*. https://www.microsoft.com/en-us/microsoft-365/roadmap?id=581864
34. *Microsoft.HorizonDb/clusters - Bicep, ARM template & Terraform AzAPI reference | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/templates/microsoft.horizondb/clusters
35. *AZ578291: Generally Available: Terraform support for Azure HorizonDB*. https://msmessagecenter.com/AZ578291/
36. *Intune’s journey to faster device management*. https://techcommunity.microsoft.com/blog/microsoftintuneblog/intune%E2%80%99s-journey-to-faster-device-management/4574234
37. *Ignite 2026 Digest | EighTwOne (821)*. https://eightwone.com/2026/11/25/ignite-2026-digest/
38. *HorizonDB: PostgreSQL for enterprises, developers, and agents on Azure and Fabric | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498
39. *What’s New in Microsoft Intune at Microsoft Ignite*. https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-ignite/4570003
40. *Ignite 2026: The next era of AI starts with the infrastructure beneath it | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azurecompute/ignite-2026-the-next-era-of-ai-starts-with-the-infrastructure-beneath-it/4574943
41. *Turn AI ambition into real business value with Power Platform - Microsoft Power Platform Blog*. https://www.microsoft.com/en-us/power-platform/blog/2026/11/18/turn-ai-ambition-into-real-business-value-with-power-platform/
42. *What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
