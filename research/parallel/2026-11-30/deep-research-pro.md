# Microsoft Ignite 2026: Additional Product Announcement Catalogue

## Executive Summary

- **Additional Official Sources**: This partial catalogue uses six product-level Microsoft posts outside your supplied URL list -> add these sources to your existing inventory rather than re-importing the Book of News.
- **Capability-Level Status**: Availability is reported separately for each capability where the product post supplies it -> do not treat an entire product as GA because one component is GA.
- **Security Coverage**: The additional verified security source concerns Microsoft Purview -> retain your existing coverage for other security products rather than treating an unsuccessful additional-source search as a new announcement.
- **Infrastructure Coverage**: Additional product posts cover Azure Monitor, AKS and Azure Container Apps -> separate monitoring, cluster infrastructure and application-runtime changes in deployment planning.
- **Cloud PC Coverage**: The Windows 365 product post provides a separate announcement source -> retain capability-specific rollout qualifications.
- **Commercial And Regional Gaps**: Fields marked "not stated" are not confirmed by the cited announcement -> obtain the applicable licensing and regional documentation before purchasing or deploying.

**Scope and limitations:** This is a verified partial catalogue, not an exhaustive inventory. Each section identifies an official product post that is not in your exclusion list. An announcement may also appear in a covered summary; it is included here only with an independent product-level source. The Azure Monitor agent-observability companion post is not imported separately, avoiding a second catalogue entry for the same announcement cluster. Publication dates, update dates and availability dates are distinct. "Not stated" means the cited source does not supply that field; it does not mean worldwide availability, no license requirement or no additional charge.

The catalogue below preserves the source's qualifications. Where a source does not explicitly identify GA, public preview, private preview, Frontier, coming soon, retirement or pricing, its status remains unconfirmed rather than being assigned a stronger category.
## Microsoft Purview: Data Security Announcements

Official source URL: https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266

Publication date: Nov 17, 2026. Update date: Nov 17, 2026. [5]

1. **Recurring classification refresh**
   - Capability/description: "Automatically re-classify data that hasn't been touched in years when classifiers are updated or improved." [5]
   - Status: Public preview. [5]
   - Availability date: January 2027. [5]
   - Regions: Not stated.
   - Audience: Data security teams and administrators. [5]
   - License/pricing prerequisite: The baseline scan and two recurring classification refreshes will be included in Microsoft 365 E5 licenses in the coming months. [5]
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

2. **Enhanced built-in sensitive information types (SITs)**
   - Capability/description: "Get precise detection out of the box with less manual tuning and customization," starting with the 100+ most widely used SITs, such as credit card and U.S. Social Security numbers, and extending to all built-in SITs over time. [5]
   - Status: Available starting January 2027. [5]
   - Availability date: January 2027.
   - Regions: Not stated.
   - Audience: Data security teams and administrators. [5]
   - License/pricing prerequisite: Not stated.
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

3. **Unified classification management experience**
   - Capability/description: "Find and manage all your classifiers in one place, with improved search and filtering." [5]
   - Status: Public preview. [5]
   - Availability date: Not stated.
   - Regions: Not stated.
   - Audience: Administrators. [5]
   - License/pricing prerequisite: Not stated.
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

4. **Auto-labeling scalability improvements**
   - Capability/description: "Now label up to 500,000 files per day, match 20M items in simulation, target sites by attribute instead of hand-picking with adaptive scopes; and apply default library labels to SharePoint libraries for data-at-rest." [5]
   - Status: Generally available; applying default library labels to SharePoint libraries for data-at-rest is public preview. [5]
   - Availability date: Not stated.
   - Regions: Not stated.
   - Audience: Administrators. [5]
   - License/pricing prerequisite: Not stated.
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

5. **Protection for sensitive data that Copilot uses**
   - Capability/description: "Apply DLP policies that prevent Copilot from processing files with sensitive data, even when those files aren't labeled." Copilot will not process prompts with attached or linked files containing sensitive data. [5]
   - Status: Public preview. [5]
   - Availability date: January 2027. [5]
   - Regions: Not stated.
   - Audience: Organizations using Microsoft Copilot and data security teams. [5]
   - License/pricing prerequisite: Not stated.
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

6. **Protection for sensitive data local agents use**
   - Capability/description: "Gain visibility into local agent activity and apply DLP policies that prevent local agents from processing sensitive data," whether it comes from a prompt or from files and tools the agent accesses. Policies can be scoped to specific agents. [5]
   - Status: Public preview. [5]
   - Availability date: January 2027. [5]
   - Regions: Not stated.
   - Audience: Security and IT teams. [5]
   - License/pricing prerequisite: Not stated.
   - Official link: Microsoft Ignite 2026 guide to Microsoft Purview: https://aka.ms/PurviewIgniteGuide26 [5]

**Existing feature and later status change:** On-demand classification was introduced the previous year as a point-in-time scan; it is evolving into recurring classification refresh. [5] The auto-labeling capability is described as generally available, while data-at-rest default library labels are in public preview. [5]

**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Windows 365: Cloud PC Announcements

Official source URL: https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006

Publication date: Nov 17, 2026. Updated: Nov 18, 2026. [10] [10]

- Windows 365 for Agents - Existing feature; now eligible for Copilot Credits, enabling unified AI billing, governance, reporting, and cost management. Status: available; availability date: not stated; regions: not stated; audience: organizations using AI agents; license/pricing prerequisite: eligible Microsoft AI services with usage-based billing and Copilot Credits. Official links: https://www.microsoft.com/windows-365/agents and https://learn.microsoft.com/microsoft-365/copilot/usage-based-billing-overview-copilot-credits [10]
- Windows 365 for Agents in Copilot Studio - New computer-use tool integration. Status: available in the standard harness; Microsoft Copilot harness preview starting in December; regions: not stated; audience: agent builders; license/pricing prerequisite: not stated. Official link: https://www.microsoft.com/copilot/products/copilot-studio [10]
- Windows 365 for Agents in Microsoft Foundry - New MCP integration for computer-use tasks on governed Cloud PCs. Status: limited preview; availability: early next year; regions: not stated; audience: agent builders; license/pricing prerequisite: not stated. Official links: https://azure.microsoft.com/products/ai-foundry and https://aka.ms/W365AFoundrysignup [10]
- On-premises application access for agents - New capability using agent identities. Status: preview; availability date: not stated; regions: not stated; audience: organizations using governed Cloud PCs; license/pricing prerequisite: not stated. Official link: https://learn.microsoft.com/windows-365/agents/onpremise-access-agents [10]
- Persistent Cloud PCs for Windows 365 for Agents - New support for long-running business-process automation. Status: Frontier private preview; availability date: not stated; regions: not stated; audience: organizations deploying autonomous agents; license/pricing prerequisite: Microsoft Frontier Program or preview enrollment. Official links: https://aka.ms/pcpcsignup and https://www.microsoft.com/copilot/resources/frontier-business-users [10]
- Direct Stream - Existing cloud-streaming investment; users can connect within seconds, with nearly 300% better connection reliability under challenging conditions than at Windows 365 launch. Status: available; availability date and regions: not stated; audience: Cloud PC users; license/pricing prerequisite: not stated. Official link: https://learn.microsoft.com/windows-365/enterprise/whats-new [10]
- Direct Stream for GPU-enabled Cloud PCs - New enhancements with 4:4:4-equivalent color, sharper text, up to two 4K/60 fps streams, low latency, and lower bandwidth use. Status: public preview early next year, with limited preview in select regions; availability date: early next year; audience: users of graphically intensive applications; license/pricing prerequisite: GPU-enabled Windows 365 Cloud PC; NVIDIA RTX PRO 6000 Blackwell Server Edition GPUs are being optimized. Official links: https://www.microsoft.com/windows-365/gpu-enabled-cloud-pc and https://aka.ms/DirectStreamGPUPreview [10]
- Windows 365 admin assistant - New agentic troubleshooting experience in Intune. Status: public preview; availability date: not stated; regions: not stated; audience: IT admins; license/pricing prerequisite: Microsoft Intune admin center. Official link: https://learn.microsoft.com/windows-365/enterprise/admin-assistant [10]
- Windows 365 monitoring and reporting platform - New generally available Intune platform for connection health, users, devices, and configurations. Status: generally available; availability date and regions: not stated; audience: IT admins; license/pricing prerequisite: Microsoft Intune. Official link: https://learn.microsoft.com/windows-365/enterprise/cloud-pc-monitoring-overview [10]
- Windows App MAM for Windows - New mobile application management protections for Cloud PC data on managed or unmanaged devices. Status: public preview; availability date and regions: not stated; audience: users accessing Cloud PCs through Windows App; license/pricing prerequisite: not stated. Official link: https://learn.microsoft.com/intune/app-management/protection/enable-mam-windows [10]
- Context-based redirections - New or newly announced generally available support to dynamically control clipboard, drive, printer, and USB capabilities by authentication context. Status: generally available; availability date and regions: not stated; audience: organizations using Windows 365 or Azure Virtual Desktop; license/pricing prerequisite: Microsoft Entra authentication context. Official link: https://learn.microsoft.com/windows-365/enterprise/context-based-redirections [10]
- Output Protection and input protection - Output Protection is generally available; input protection is in preview to protect keyboard, mouse, and display paths. Status: mixed availability; availability date and regions: not stated; audience: Windows 365 and Azure Virtual Desktop organizations; license/pricing prerequisite: not stated. Official link: https://learn.microsoft.com/windows-365/enterprise/windows-cloud-io-protection [10]
- WinRE Startup Repair, Microsoft-hosted network enhancements, and Windows 365 early release - New resilience capabilities. Status: Startup Repair preview early next year; other statuses and availability dates: not stated; regions: not stated; audience: IT organizations; license/pricing prerequisite: not stated. Official link: not provided. [10]
- Windows 365 Reserve license stacking - New ability to assign multiple Reserve licenses to one user. Status: private preview; availability: December; regions: not stated; audience: organizations extending access during disruptions; license/pricing prerequisite: multiple Windows 365 Reserve licenses. Official link: https://www.microsoft.com/windows-365/reserve [10]
- Windows 365 Flex Shared snapshot-based reset - New reset to an organization-defined state after every sign-out. Status: public preview; availability date and regions: not stated; audience: task-based-work organizations; license/pricing prerequisite: Windows 365 Flex Shared. Official link: https://www.microsoft.com/windows-365/frontline [10]
- Windows 365 Cloud Apps publishing updates - New local-file-path app selection and Start-menu placement; UES now expands and cleans storage automatically. Status: available; availability date and regions: not stated; audience: Windows 365 Cloud Apps administrators; license/pricing prerequisite: Windows 365 Cloud Apps. Official link: https://www.microsoft.com/windows-365/frontline [10]
- Windows App in-session connection experience - New ability to switch connections, adjust monitors/layout, and use a refreshed connection bar without leaving a session. Status: public preview; availability date and regions: not stated; audience: Windows App for Windows users; license/pricing prerequisite: not stated. Official link: https://learn.microsoft.com/windows-app/overview [10]
- HID redirection - New performance and control for HID-compliant devices. Status: preview; availability date and regions: not stated; audience: Windows App users; license/pricing prerequisite: opt-in preview. Official link: not provided. [10]
- Windows 365 Link and Logitech peripherals bundle - New bundle available through select resellers. Status: available; availability date and regions: not stated; audience: users starting with a Cloud PC device; license/pricing prerequisite: purchase through select resellers. Official link: https://hub.sync.logitech.com/learn/post/msft-link-hdAyonHIDSXHlYz [10]
- Webex VDI Plugin and Zoom VDI Plugin for Cloud PC devices - New third-party communication-app optimization. Status: preview in December; regions: not stated; audience: Cloud PC device users; license/pricing prerequisite: not stated. Official link: https://aka.ms/W365CPCDevicesPlugins [10]

**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Azure Monitor: Observability Announcements

Official source URL: https://techcommunity.microsoft.com/blog/AzureObservabilityBlog/whats-new-in-azure-monitor-at-ignite-2026/4573974

- Publication: Nov 17, 2026; updated Nov 18, 2026. Audience: developers, SREs, and IT operations teams. [4] Availability date, regions, license, and pricing prerequisite: not stated.
- Agent details in Application Insights: per-agent metrics, errors, tool calls, models, and tokens correlated with application and infrastructure signals. Status: not stated. [4] Link: https://learn.microsoft.com/en-us/azure/azure-monitor/app/agents-view [4]
- External-agent linking: observe agents built outside Foundry. Status: generally available. [4] Link: https://aka.ms/AzMon_AgentObs [4]
- Agent fleet view: compare health and usage across agents. Status: public preview. [4] Availability date and regions: not stated. Link: https://aka.ms/AzMon_AgentObs [4]
- Per-agent token usage and cost tracking. Status: private preview. [4] Availability date and regions: not stated. Link: https://aka.ms/AzMon_AgentObs [4]
- Trace Analytics: stitches spans across resources into key transactions, drives SLI metrics, alerts, and dashboards, and compares healthy and failing transactions, including GenAI interactions. Status: not stated. [4] Link: https://aka.ms/AzMonTracesPreview [4]
- Foundry evaluations view: tracks agent quality at scale. Status: new announcement; status not stated. [4] Link: https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluate-generative-ai-app [4]
- Protected tables: gives GenAI prompts and responses their own RBAC. Status: public preview. [4] Link: https://aka.ms/ProtectGenAIContent [4]
- PII redaction: detects and masks emails and SSNs in Log Analytics. Status: public preview. [4] Link: https://aka.ms/ProtectGenAIPii [4]
- Cross-agent debugging: brings telemetry from Copilot Studio agents, GitHub Copilot, and Azure Copilot. Status: public preview. [4]
- Multimodal inspection: inspect images, PDFs, and audio in agent interactions. Status: private preview. [4]
- OpenTelemetry onboarding for Azure VMs, scale sets, and AKS, plus AKS control-plane metrics. Status: generally available. [4] Link: https://aka.ms/AzMonOTLPIgnite2026 [4]
- Monitoring Coverage: coverage views for VMs, AKS, and Arc-enabled Kubernetes, with batch recommendations for up to 100 resources. Status: not stated. [4] Link: https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/monitoring-coverage [4]
- Azure Observability skills plugin for coding agents: detects, investigates, remediates, and validates issues end to end. Status: public preview. [4] Link: https://aka.ms/AzObsSkillsPlugin [4]
- Azure Monitor health models: converts signals and dependencies into workload-health views with SLIs, SLOs, dependency impact, and blast radius. Status: generally available. [4] Link: http://aka.ms/ahmgablog [4]
- Azure Monitor log mirroring to Microsoft Fabric: correlates errors and latency with transaction and customer data to assess revenue at risk. Status: public preview continuation. [4]
- Long-term retention: keeps data for up to 12 years; commitment tiers optimize pricing. Status: not stated. [4]
- Azure Monitor pipeline: managed OpenTelemetry collection for logs, metrics, and traces at terabyte scale, with Linux VM and server hosting. Status: public preview additions. [4] Link: https://aka.ms/AzMonVMSupport [4]
- Enhanced data transformations: controls what lands in the workspace. Status: public preview. [4]
- Schemaless ingestion: keeps undeclared properties in a dynamic column. Status: not stated. [4] Link: http://aka.ms/SchemalessIngestion [4]

For every item, availability date, regions, audience-specific restrictions, and license or pricing prerequisite are not stated unless explicitly noted above.

**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Azure Kubernetes Service: Cluster Announcements

Official source URL: https://techcommunity.microsoft.com/blog/appsonazureblog/run-models-and-agents-on-your-own-kubernetes-clusters-aks-at-microsoft-ignite-20/4573912

Publication/update date for all items: Nov 17, 2026.[7] Availability dates, regions, audience, and license/pricing prerequisites are not stated unless noted.

- **AKS AI Manager for Foundry:** Deploys open-weight models and Foundry-hosted agents onto existing AKS clusters; status: introduced at Ignite 2026. Official link: not stated.[7] Audience: organizations needing Foundry workflows on infrastructure their platform team secures.[7]
- **Open-weight models from Foundry to AKS:** Status: limited preview. Users select a model in Foundry and deploy it to their own governed AKS cluster; GPUs and regions are chosen based on cost, latency, and data residency.[7] Official link: https://aka.ms/byoaks-foundry-registration/.[7]
- **Hosted agents on AKS:** Status: preview. Official registration link: https://aka.ms/byoaks-foundry-registration/.[7] Availability date, regions, audience, and pricing prerequisites: not stated.
- **Agent Sandbox extension for AKS:** Provides sandbox creation, lifecycle management, pre-warmed pools, Kata microVM isolation, or an ACI serverless runtime; status: preview.[7] Official link: https://aka.ms/aks/agent-sandbox/.[7]
- **Pod Snapshot cluster extension:** Saves supported pod memory and process state to Azure Blob Storage and restores it on demand; status: not stated.[7] Official link: https://aka.ms/aks/pod-snapshot/.[7]
- **Pod sandboxing kata runtime class:** Starts pods from a pre-initialized VM template with lower per-pod memory overhead; status: preview.[7] Official link: https://aka.ms/aks/pod-sandboxing/.[7]
- **Managed GPU node pools:** Manages the GPU driver, Kubernetes device plugin, and metrics exporter, with metrics flowing into Azure Monitor; status: generally available.[7] Official link: https://aka.ms/aks/managed-gpu/.[7]
- **Node autorepair and CNI autorepair:** Node autorepair can provision a replacement before removing an unhealthy node; CNI autorepair detects supported pod startup failures; status: preview.[7] Official links: https://learn.microsoft.com/en-us/azure/aks/node-auto-repair/ and https://aka.ms/chaos-studio/.[7]
- **Managed StandardV2 NAT gateway:** New applicable clusters receive zone redundancy, up to 100 Gbps throughput, IPv4/IPv6 addresses, and flow logs; status: GA.[7] Official link: https://learn.microsoft.com/azure/aks/nat-gateway.[7]
- **Azure Kubernetes Fleet Manager capabilities:** Cross-cluster networking, security patch auto-upgrades, scheduled start gates, label-based update groups, and multi-cluster identity binding management; statuses: GA except identity binding management, which is preview.[7] Official links: https://aka.ms/kubernetes-fleet/networking/cross-cluster/, https://aka.ms/kubernetes-fleet/auto-upgrade/security-patch, https://aka.ms/kubernetes-fleet/safe-updates/scheduled-start, https://aka.ms/kubernetes-fleet/safe-updates/label-groups, and https://aka.ms/kubernetes-fleet/manage/identity-bindings/.[7]
- **AKS Desktop previews:** Bare-metal support without an inbound firewall port, AI Assistant with AKS Skills and AKS MCP, and Headlamp plugins; status: preview.[7] Official link: https://learn.microsoft.com/en-us/azure/aks/aks-desktop-headlamp-plugins.[7]
- **AKS Investigator:** Read-only, AI-assisted local incident investigations for disconnected AKS on Azure Local; status: preview.[7] Official link: not stated.
- **Azure Chaos Studio AKS scenarios:** Pod-level faults and a report for every run; status: GA.[7] Official link: https://aka.ms/chaos-studio.[7]


**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Azure Container Apps: Application Announcements

Official source URL: https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-container-apps-at-ignite26/4573042

- **Azure Container Apps Sandboxes:** Publication date: Nov 17, 2026. Announcement: Sandboxes are generally available, as a first-class resource type alongside apps, jobs, and dynamic sessions, providing isolated microVM environments for building agent platforms. [6] [6] Availability date: not stated. Regions: not stated. Audience: teams building their own agent platforms and agents running untrusted code. [6] [6] License or pricing prerequisite: stopped sandboxes incur no compute charges; other pricing or licensing prerequisites are not stated. [6] Official links: https://sandboxes.azure.com/docs/sandboxes/ and https://techcommunity.microsoft.com/blog/appsonazureblog/azure-container-apps-sandboxes-now-generally-available/4559125 [6] [6]

- **Azure Container Apps Express:** Publication date: Nov 17, 2026. Announcement/status: Express is generally available and is the fastest way to deploy a container image as an internet-reachable app without provisioning an environment. [6] [6] Capability: no environment, networking, or scaling-rule configuration is required; apps start in seconds, scale automatically to and from zero, and are billed per second. [6] Availability date: not stated. Regions: more than 40 Azure regions. [6] Audience: developers shipping SaaS apps, APIs, web dashboards, and prototypes, and agents deploying MCP servers, tool-use endpoints, and human-in-the-loop UIs. [6] License or pricing prerequisite: per-second billing is stated; other prerequisites are not stated. [6] Official link: https://learn.microsoft.com/en-us/azure/container-apps/express-overview [6] [6]

- **Azure SRE Agent integration:** Publication date: Nov 17, 2026. Announcement/status: Azure Container Apps has built-in integration with Azure SRE Agent, and the Container Apps portal provides interactive debugging launched in preview. [6] [6] Capability: developers can start a serverless, on-demand session from any container app for evidence-backed root-cause analysis and expert answers without deploying anything. [6] Availability date: preview availability date not stated. Regions: not stated. Audience: developers debugging container apps. [6] License or pricing prerequisite: not stated. Official links: https://sre.azure.com/ and https://aka.ms/aca/sreagent/ [6]

- **Azure Container Apps as an Azure Migrate target:** Publication date: Nov 17, 2026. Announcement/status: Azure Container Apps is available as a target in Azure Migrate. [6] [6] Capability: Azure Migrate can discover and assess Java web apps on Apache Tomcat and .NET web apps on .NET Core, plan a move to ACA with a wave plan, and continue through GitHub Copilot app modernization for code changes, containerization, and deployment. [6] Availability date: not stated. Regions: not stated. Audience: teams migrating Java and .NET web apps to ACA. [6] License or pricing prerequisite: not stated. Official link: https://techcommunity.microsoft.com/blog/appsonazureblog/introducing-azure-container-apps-as-a-target-workload-in-azure-migrate/4571669 [6]

- **Regional expansion:** Publication date: Nov 17, 2026. Announcement/status: six new ACA regions were added: Germany North, New Zealand North, Chile Central, Korea South, Belgium Central, and Jio India Central. [6] [6] Availability date: not stated. Audience, license or pricing prerequisite: not stated. Express is available in more than 40 Azure regions. [6]

- **Visual Studio Code integration:** Publication date: Nov 17, 2026. Announcement/status: Azure Container Apps Sandboxes are integrated directly into Visual Studio Code. [6] [6] Capability: developers can execute commands, create snapshots, and manage sandbox lifecycles from the ACA extension. [6] Availability date and regions: not stated. Audience: developers. License or pricing prerequisite: not stated. Official link: https://techcommunity.microsoft.com/blog/appsonazureblog/introducing-azure-container-apps-sandboxes-in-visual-studio-code/4573296 [6]

- **Bring Your Own Orchestrator for ACA Jobs:** Publication date: Nov 17, 2026. Announcement/status: the collection provides 13 community-maintained templates connecting orchestrators such as Airflow, Temporal, Argo Workflows, Dagster, Prefect, Durable Functions, and Logic Apps Standard to ACA Jobs. [6] [6] Availability date and regions: not stated. Audience: teams that already have an orchestrator and use ACA Jobs for batch processing, ETL, machine learning, or completion-based tasks. [6] License or pricing prerequisite: not stated. Official link: https://techcommunity.microsoft.com/blog/AppsonAzureBlog/bring-your-own-orchestrator-to-azure-container-apps-jobs/4541275 [6]

**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Microsoft Fabric: Data Warehouse Announcements

Official source URL: https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-data-warehouse-at-ignite-built-for-ai-era-analytics/5414274

Publication/update date: November 17, 2026 at 10:30 AM; exact publication time zone not stated. [9]

- **SQL analytics endpoint metadata sync**  -  Capability: metadata sync; description: tables in OneLake are always visible and queries return fresh data; status: generally available; availability date: not stated; regions: not stated; audience: SQL analytics endpoint users; pricing/license prerequisite: not stated; official link: not stated. [9]
- **Distributed shuffle and task scheduling**  -  Capability: faster query engine; description: accelerates data movement and improves resource use and query-task speed; status: rolled out; availability date: not stated; regions: not stated; audience: Fabric Data Warehouse users; pricing/license prerequisite: not stated; official link: not stated. [9]
- **Cache cooldown**  -  Capability: SQL-pool cache control; description: controls how long data stays cached; status: coming in November; availability date: November, year not stated; regions: not stated; audience: users balancing performance and cost; pricing/license prerequisite: not stated; official link: not stated. [9]
- **On-demand billing**  -  Capability: consumption-based billing; description: capacity budgets and workspace ceilings; status: preview; availability date: not stated; regions: not stated; audience: Data Warehouse users; pricing/license prerequisite: Data Warehouse consumption is separate from other workload categories; official link: not stated. [9]
- **Custom SQL pools**  -  Capability: workload resource controls; description: sets maximum resource shares and separates workloads; status: generally available; availability date: not stated; regions: not stated; audience: users tuning read/write workloads; pricing/license prerequisite: not stated; official link: https://learn.microsoft.com/fabric/data-warehouse/custom-sql-pools [9]
- **GPU-based query acceleration**  -  Capability: GPU acceleration; description: targets high-concurrency analytical workloads; status: limited preview; availability date: released in August; regions: not stated; audience: interactive reporting and AI-driven exploration users; pricing/license prerequisite: not stated; official link: not stated. [9]
- **Data Warehouse MCP server and Agent Skills**  -  Capability: AI-tool integration; description: agents can explore schemas, write SQL, troubleshoot queries, and manage workloads; status: not stated; availability date: not stated; regions: not stated; audience: developers and warehouse operators; pricing/license prerequisite: not stated; official links: https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server and https://learn.microsoft.com/fabric/fundamentals/skills-for-fabric-overview [9]
- **Fabric IQ integration**  -  Capability: ontology-based business context; description: grounds natural-language answers in governed enterprise data; status: not stated; availability date: not stated; regions: not stated; audience: Fabric data-agent users; pricing/license prerequisite: not stated; official link: https://learn.microsoft.com/fabric/iq/overview [9]
- **Workspace monitoring integration**  -  Capability: shared warehouse monitoring; description: connects workspace signals with individual queries; status: not stated; availability date: not stated; regions: not stated; audience: warehouse operators; pricing/license prerequisite: not stated; official link: https://learn.microsoft.com/fabric/data-warehouse/warehouse-workspace-monitoring [9]
- **T-SQL enhancements**  -  Capability: FROM-first queries, GROUP BY ALL, QUALIFY, regular expressions, analytical aggregates, and richer user-defined functions; status: not stated; availability date: not stated; regions: not stated; audience: SQL developers; pricing/license prerequisite: not stated; official links: https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/t-sql-language-enhancements-in-microsoft-fabric-data-warehouse-preview/5375433 and https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/new-analytical-functions-in-microsoft-fabric-data-warehouse-preview/5375432 [9]
- **SQL web experience**  -  Capability: table overviews, no-code table designer, visualizations, redesigned Object Explorer/results grids, and IntelliSense; status: not stated; availability date: not stated; regions: not stated; audience: SQL developers; pricing/license prerequisite: not stated; official link: not stated. [9]
- **Warehouse Clones**  -  Capability: point-in-time read/write environments; status: limited private preview; availability date: not stated; regions: not stated; audience: development, testing, reporting, and recovery teams; pricing/license prerequisite: not stated; official link: not stated. [9]
- **CI/CD 2.0 with DacFx**  -  Capability: schema-aware deployment and lifecycle automation; status: not stated; availability date: not stated; regions: not stated; audience: Warehouse and SQL analytics endpoint teams; pricing/license prerequisite: not stated; official link: not stated. [9]
- **Connectivity and security improvements**  -  Capability: Private Link client path, OneLake permissions, user mapping, audit filtering, workspace identity, and server aliases; status: server aliases coming in November; other statuses not stated; availability date: November for aliases, otherwise not stated; regions, audience, and pricing/license prerequisite: not stated; official link: not stated. [9]
- **Incremental migration**  -  Capability: move selected objects in waves with conflict resolution; status: not stated; availability date: not stated; regions: not stated; audience: warehouse modernization teams; pricing/license prerequisite: not stated; official link: https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/incrementally-migrate-and-re-migrate-database-objects-with-migration-assistant-f/5376060 [9]
- **Teradata support**  -  Capability: converts tables, views, functions, macros, stored procedures, and BTEQ scripts; status: not stated; availability date: not stated; regions: not stated; audience: Teradata migration users; pricing/license prerequisite: not stated; official link: https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/simplify-teradata-migrations-with-fabric-migration-assistant-preview/5376058 [9]
- **Synapse dedicated SQL pool migration skill**  -  Capability: agent-assisted migration guidance; status: not stated; availability date: not stated; regions: not stated; audience: Synapse migration users; pricing/license prerequisite: not stated; official link: not stated. [9]

**Catalogue action:** Use the capability-level status and rollout language above; any unreported region, license prerequisite or availability date remains not publicly confirmed in this source.


## Changes Since 24 November And Remaining Coverage

**No post-24-November status transition is established by the evidence assembled for this catalogue.** This is not a finding that no transitions occurred. In particular, a December GA date announced at Ignite is a scheduled milestone, not evidence that a preview changed status after 24 November. No new December GA confirmation should be inferred from an unchanged announcement.

| Requested area | Additional-catalogue result |
|---|---|
| Security Copilot | No additional qualifying announcement established beyond your covered sources. An earlier Security Copilot E5 article is not treated as an Ignite 2026 launch. |
| Microsoft Teams | No additional qualifying announcement established. The platform what's-new material retrieved does not establish a new Ignite announcement outside your supplied Teams developer source. |
| Power Automate, Power Pages, Copilot Studio | No additional qualifying product announcement established outside your supplied Power Platform and Copilot sources. Release-plan entries alone are not classified as Ignite announcements. |
| Intune, Microsoft Defender, Entra | No additional qualifying announcement established outside your supplied product roundups. URL capitalization variants are not new sources. |
| Azure Virtual Desktop | No additional Ignite-specific announcement established from the retrieved what's-new page. |
| Visual Studio and .NET | No qualifying Ignite-specific addition established. General release notes or a release article do not, by themselves, establish an Ignite announcement. |
| Exchange Online and Viva | No additional qualifying announcement established outside your supplied coverage. |
| Licensing and pricing | No separate qualifying Ignite pricing announcement established. Missing license details in individual entries remain unconfirmed. |
| Healthcare, retail, manufacturing, financial services and public sector | No additional official, industry-specific product launch established. Partner event pages and industry use cases are not counted as Microsoft product announcements. |

These are gaps in this partial catalogue, not claims that Microsoft made no announcements in those areas. No third-party-only announcement is promoted into the verified catalogue.

## Synthesis

The additional sources serve different operational decisions: Purview addresses data-security capabilities; Windows 365 addresses Cloud PC delivery; Azure Monitor addresses observability; AKS addresses cluster infrastructure; Container Apps addresses application execution; and the Fabric post addresses warehouse capabilities. Their capability-level evidence is set out above.

Compare these entries along three separate dimensions: **release maturity**, **deployment scope** and **commercial prerequisites**. A preview label answers whether a capability is production-released, not where it is available; a publication date answers when the announcement appeared, not when every tenant receives it; and an omitted price does not establish an included entitlement. The useful next step is to merge these independent product-source records into the existing inventory using product plus capability as the deduplication key, while retaining the source URL and its specific status qualification.

## References

1. *Visual Studio Insiders release notes | Microsoft Learn*. https://learn.microsoft.com/en-us/visualstudio/releases/2026/release-notes-insiders
2. *What's new in Azure Virtual Desktop? - Azure - Azure Virtual Desktop | Microsoft Learn*. https://learn.microsoft.com/en-us/azure/virtual-desktop/whats-new
3. *Agent observability in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azureobservabilityblog/agent-observability-in-azure-monitor-at-ignite-2026/4573966
4. *What's new in Azure Monitor at Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/AzureObservabilityBlog/whats-new-in-azure-monitor-at-ignite-2026/4573974
5. *Secure the data that fuels AI with Microsoft Purview | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266
6. *What's new in Azure Container Apps at Ignite'26 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/whats-new-in-azure-container-apps-at-ignite26/4573042
7. *Run models and agents on your own Kubernetes clusters: AKS at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/appsonazureblog/run-models-and-agents-on-your-own-kubernetes-clusters-aks-at-microsoft-ignite-20/4573912
8. *Teams Platform Developer Announcements - Teams | Microsoft Learn*. https://learn.microsoft.com/microsoftteams/platform/whats-new
9. *Fabric Data Warehouse at Ignite: Built for AI-era analytics | Microsoft Fabric Community*. https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-data-warehouse-at-ignite-built-for-ai-era-analytics/5414274
10. *Windows 365 at Ignite 2026: Introducing new Cloud PC capabilities for people, agents and IT*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/windows-365-at-ignite-2026-introducing-new-cloud-pc-capabilities-for-people-agen/4570006
