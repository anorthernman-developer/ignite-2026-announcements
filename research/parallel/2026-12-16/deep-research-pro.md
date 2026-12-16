# Microsoft Ignite 2026: Additional Announcements and Status Check

## Executive Summary

- **This is a partial catalogue**: The Azure Databricks announcements below are supported by an official Ignite post not identified in the exclusion list. A complete item-by-item comparison against every excluded page was not completed, so they remain **provisional additions**, not a certified exhaustive list. [1]
- **Copilot-to-data integration**: The Genie One plugin lets Microsoft 365 Copilot and Copilot Cowork call Databricks Genie for a data question within a wider task. Microsoft does not state its release stage, regions or licensing in the post. [1]
- **Direct data access**: A Genie app in Teams and Microsoft 365 Copilot offers a conversational route to Databricks data. Its availability and licensing also require confirmation before deployment. [1]
- **Governance integration**: Microsoft describes Genie Ontology alongside Microsoft IQ and synchronization of Genie agents into the Microsoft 365 agent registry. These are separate data-context and agent-oversight functions. [1] [1]
- **Copilot Code GA is not publicly confirmed by the evidence checked**: The official roadmap entry describes a December 2026 rollout start but shows **In development**; that is not proof of general availability or completion. [5]
- **No post–15 December status change is verified here**: A December rollout target, an expected completion date and an actual transition to GA are different claims. Do not use a planned date as a deployment commitment without checking the relevant tenant and current product documentation. [5]

## Scope and verification

The catalogue is restricted to capabilities explicitly associated with Ignite in an official source, rather than treating every November or December update as an Ignite announcement. It groups related descriptions into capabilities to avoid counting multiple use cases as separate product releases. **“Not stated” means the cited announcement did not provide the detail; it does not mean the feature is unavailable.**

The enhanced Copilot in Viva Engage, for example, is described in a separate November 18 post, but its principal capabilities are also described in the excluded Viva Engage Ignite roundup. It is therefore **not counted as a new catalogue entry** merely because another official page discusses it. The detailed post says rollout was expected globally from mid-November through mid-December and required a Microsoft 365 Copilot license; it does not establish that rollout completed on schedule. [3] [2]

The exclusions and the Book of News have not been exhaustively compared at individual-feature level with every candidate. In particular, the entries below should be checked against the complete excluded-source set before being incorporated into a definitive gap register.

## Security, identity and endpoint management

**No additional Security Copilot, Purview, Intune, Defender, Entra, Windows 365 or Azure Virtual Desktop announcement is included as a verified net-new entry in this partial catalogue.** This is a coverage limitation, not a finding that Microsoft made no additional announcements in those areas. In particular, the government-cloud alerting information available in the supplied context comes from an excluded Windows 365 recap and has not been independently established here as an uncovered Ignite announcement. [7]

## Collaboration, business applications and industries

The Databricks integrations in the next section touch Teams, Copilot, Copilot Studio, Entra, Purview and Defender, but should not be mistaken for a complete inventory of announcements for those products. Microsoft says its existing Copilot Studio workspace-wide MCP endpoint was **previously announced**; that earlier endpoint is not counted as a new Ignite capability. [1]

No additional product-level Ignite entries for Teams, Exchange Online, Power Automate, Power Pages, Viva or the requested industry verticals have been sufficiently checked against the exclusions to include in the catalogue. A missing entry should not be read as evidence that a product team published no follow-up.

## Azure, data and developer platform

The following are **provisional, official-source additions**, grouped by capability. All share the same source: Microsoft’s Azure Databricks post, published **17 November 2026**, Azure Databricks delivers new integrations for enterprise intelligence. The post explicitly associates the integrations with Ignite. [1]

| Product family / product | Capability and short description | Status; availability date and regions | Audience; licensing prerequisites |
|---|---|---|---|
| Azure data / Azure Databricks and Microsoft 365 Copilot | **Genie One plugin**: Copilot or Cowork delegates a scoped Databricks data question to Genie as part of a broader task, using MCP. [1] | Release stage, availability date and regions **not stated** in the post. | Business users and data teams; Azure Databricks and the relevant Copilot experience are involved. Specific licensing prerequisites **not stated**. |
| Azure data / Azure Databricks, Teams and Microsoft 365 Copilot | **Genie app**: A conversational app provides direct access to Genie for data questions in Teams and Microsoft 365 Copilot. [1] | Release stage, availability date and regions **not stated**. | People exploring Databricks data; specific licensing prerequisites **not stated**. |
| Azure data and AI / Genie Ontology and Microsoft IQ | **Business meaning for AI**: Genie Ontology supplies Databricks data semantics, metrics and usage context alongside Microsoft IQ; Unity Catalog permissions gate data access. [1] | Release stage, availability date and regions **not stated**. | Data teams, AI builders and users of governed enterprise data; specific licensing prerequisites **not stated**. |
| Azure data and security / Databricks Genie and Microsoft 365 agent registry | **Agent inventory and oversight**: Genie agents synchronize to the Microsoft 365 agent registry, supporting inventory and oversight alongside Agent 365 and Microsoft security and identity services. [1] | Release stage, availability date and regions **not stated**. | Enterprise IT, security and agent-governance teams; specific licensing prerequisites **not stated**. |

The same post says extending registry integration to **Agent Bricks agents and tools** is joint work in progress. It should be treated as a direction, not as a released integration or a confirmed preview date. [1]

The December 10 Azure App Service standup recap is an official follow-up, but its discussion of App Service updates was not sufficiently reconciled against the excluded App Service Ignite roundup for inclusion as new entries. The recap itself labels geo-redundancy public preview; that label alone does not establish that it is absent from the excluded material. [4] [4]

## Post-Ignite status changes and Copilot Code

**Copilot Code:** I did not verify a public official Microsoft page, published or updated after **15 December 2026**, that confirms its general availability. The official Microsoft 365 roadmap entry, ID 571887, shows **In development** and a **December 2026 rollout start**. A rollout start is not, by itself, a GA confirmation. The roadmap entry’s publication date is not stated in the evidence available here. [5]

Microsoft’s Use Copilot Code documentation, updated **15 December 2026**, describes using the product, but the material checked does not independently establish a post–15 December GA announcement. [6] No qualifying status transition for Foundry hosted agents on customers’ own AKS was verified either. This does not establish that no transition occurred; it means the evidence here is insufficient to report one.

## Synthesis

For planning, distinguish three dimensions: **function**—the Databricks entries span data access, business semantics and governance; **readiness**—their source does not specify release stages; and **coverage**—their absence from every excluded page remains to be checked. Treat them as a shortlist for product-owner validation, not as a deployment-ready or exhaustive inventory. [1] [1]

For Copilot Code, continue to treat December as a **roadmap rollout target**, not confirmed GA, until Microsoft publishes an explicit public status change or the organization verifies the applicable tenant notice. Prioritize completing the exclusion comparison and checking current official licensing, regions and sovereign-cloud availability before making procurement or rollout decisions. [5]

## References

1. *Azure Databricks delivers new integrations for enterprise intelligence to use, build, and govern AI | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/azure-databricks/azure-databricks-delivers-new-integrations-for-enterprise-intelligence-to-use-bu/4574157
2. *Introducing the enhanced Microsoft Copilot in Viva Engage | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_engage_blog/introducing-the-enhanced-microsoft-copilot-in-viva-engage/4574225
3. *From conversations to intelligence: What's new for Viva Engage at Microsoft Ignite 2026 | Microsoft Community Hub*. https://techcommunity.microsoft.com/blog/viva_engage_blog/from-conversations-to-intelligence-whats-new-for-viva-engage-at-microsoft-ignite/4572999
4. *Azure App Service Community Standup: Ignite 2026 Recap - Azure App Service*. https://azure.github.io/AppService/2026/12/10/app-service-ignite-2026-standup-recap.html
5. *Microsoft Copilot Roadmap | Microsoft 365*. https://www.microsoft.com/en-us/microsoft-365/roadmap?id=571887
6. *Use Copilot Code | Microsoft Learn*. https://learn.microsoft.com/en-us/copilot/code/use-code
7. *What's new in Windows 365: November 2026 recap*. https://techcommunity.microsoft.com/blog/windows-itpro-blog/what%E2%80%99s-new-in-windows-365-november-2026-recap/4558779
