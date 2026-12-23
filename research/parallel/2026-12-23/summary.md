# Run 16 summary: 23 December 2026

- Time: 23 December 2026, 09:35 GMT
- Deep research: Parallel pro processor (`trun_249f1a154b1848179ef9d0863273523c`), excluding 133 cited source pages (13,531 characters), completed in about 1 minute 30 seconds via `parallel-cli`.
- Sweeps: four Parallel web searches via the Parallel MCP server (monitor query, dated follow-up and status sweep, gap-area sweep, and Copilot Code GA and licensing sweep).
- Roadmap check: Microsoft 365 roadmap 571887 (Copilot Code) remains Rolling out (last modified 16 December 2026).
- Added: 5 announcements (total now 288, all from Ignite 2026), sourced from the official Azure SQL Dev Corner Ignite 2026 post (16 November 2026) and the Microsoft SQL Year in Review (10 December 2026):
  - SQL Server Management Studio (SSMS) (1): GitHub Copilot Bring Your Own Model (BYOM) including Foundry Local, local Azure SQL Database container creation, Hot Exit and improved BACPAC/DACPAC wizards in preview, plus Fabric Database Hub integration GA.
  - MSSQL extension for Visual Studio Code (1): v1.48 Query Performance Dashboard (preview), Local-to-Cloud Deployment Wizard (public preview), Object Explorer Database Hub launch and Query Results Grid GA.
  - Data API builder and SqlPackage (1): Data API builder in-place redeploy and local CLI execution without Docker, Azure SQL Dev Hub expanded preview and SqlPackage 170.6 (previewed at Ignite, GA 24 November 2026).
  - Azure SQL (1): Managed Instance zone-redundant Next-gen General Purpose tier GA, PITR/LTR backup immutability and Azure Migrate Runbooks preview; Azure SQL Database regex dynamic data masking, AES TDE customer-managed keys and fuzzy string matching GA, plus TDE scan suspend/resume, database-level managed identity, Fabric Activator alerts and Modernize CLI (App+DB).
  - SQL Server and Fabric SQL (1): SQL Server 2025 on Ubuntu 26.04 LTS and Arc-enabled SQL Server BPA v2 public preview, Delos Cloud expansion for SQL Server on Azure VMs, and Fabric SQL PITR for deleted databases and smaller max vCore options GA.
- Status changes: none confirmed on an official Microsoft page since 22 December 2026.
- Build: pushing `scripts/data.py` triggers the GitHub Actions workflow to rebuild `data/announcements.xlsx`, `data/announcements.csv`, `data/announcements.json`, `LLM.TXT` and `taxonomy/`.
