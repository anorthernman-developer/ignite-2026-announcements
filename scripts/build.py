"""Build every derived file in the repo from scripts/data.py.
Run from the repo root: python scripts/build.py"""
import csv, json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
import data
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

RUN_DATE = "2027-01-01"
RUN_TIME = "09:45 GMT"
REPO = "https://github.com/anorthernman-developer/ignite-2026-announcements"
FAM_CODE = {data.F_COP:"COP",data.F_AG:"AGT",data.F_IQ:"IQ",data.F_AI:"AI",data.F_AZ:"AZ",data.F_DATA:"DATA",data.F_DEV:"DEV",
            data.F_SEC:"SEC",data.F_WIN:"WIN",data.F_EDGE:"EDGE",data.F_BIZ:"BIZ",data.F_PART:"PART",data.F_LIC:"LIC",data.F_IND:"IND"}
FAM_ORDER = list(FAM_CODE)

def status_category(s):
    l = s.lower()
    if "retir" in l: return "Retirement"
    if "milestone" in l: return "Milestone"
    if l.startswith("effective") or "csp preview" in l: return "Licensing change"
    toks = l.replace(";"," ").replace(",", " ").replace("(", " ").split()
    if "mixed" in l or (("ga" in toks or "available" in toks) and ("preview" in l or "frontier" in l)): return "Mixed"
    if "frontier" in l: return "Frontier"
    if l.startswith("ga"): return "GA"
    if "public preview" in l: return "Public preview"
    if "private preview" in l or "limited" in l: return "Private or limited preview"
    if "preview" in l: return "Preview (stage not stated)"
    if "coming soon" in l: return "Coming soon"
    if "available" in l: return "GA"
    return "Announced"

# Stable ids and first_seen: reuse them from the previous data/announcements.json (matched on title)
prev = {}
if os.path.exists("data/announcements.json"):
    for r in json.load(open("data/announcements.json"))["announcements"]:
        prev[r["title"]] = r
used = {}
for r in prev.values():
    code, n = r["id"].split("-")[1], int(r["id"].split("-")[2]); used[code] = max(used.get(code, 0), n)
rows = []
for r in sorted(data.R, key=lambda r: (FAM_ORDER.index(r["product_family"]), r["product"], r["title"])):
    c = FAM_CODE[r["product_family"]]
    old = prev.get(r["title"])
    if old: rid, first = old["id"], old["first_seen"]
    else:
        used[c] = used.get(c, 0) + 1; rid, first = f"IGN26-{c}-{used[c]:03d}", RUN_DATE
    out = {"id": rid, "title": r["title"], "announced_date": "2026-11-17" if r["ignite_scope"]=="Ignite 2026" else "",
           "event": "Microsoft Ignite 2026", "ignite_scope": r["ignite_scope"], "product_family": r["product_family"], "product": r["product"],
           "capability_area": r["capability_area"], "announcement_type": r["announcement_type"], "status": r["status"],
           "status_category": status_category(r["status"]), "availability": r["availability"], "audience": r["audience"],
           "industry": r["industry"], "licensing": r["licensing"], "region": r["region"], "tags": r["tags"], "summary": r["summary"],
           "source_url": r["source_url"], "secondary_source": r["secondary_source"], "verification": r["verification"],
           "related": "", "first_seen": first, "last_updated": first if not old else (RUN_DATE if (old["status"], old["source_url"], old["summary"]) != (r["status"], r["source_url"], r["summary"]) else old["last_updated"])}
    rows.append(out)
# related: same product
byprod = {}
for r in rows: byprod.setdefault(r["product"], []).append(r["id"])
for r in rows: r["related"] = ";".join(i for i in byprod[r["product"]] if i != r["id"])
FIELDS = list(rows[0])

os.makedirs("data", exist_ok=True)
with open("data/announcements.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
json.dump({"generated": RUN_DATE, "count": len(rows), "announcements": rows}, open("data/announcements.json", "w"), indent=2, ensure_ascii=False)

CHANGELOG = [
 ("2026-12-17", "Run 13 (Parallel)", "Added 6 announcements from Ignite from a Parallel deep research run (pro processor), a monitor sweep, a status sweep and a follow-up sweep: Microsoft Perception MCP server GA (15 Dec, status change), Entra Agent ID for agents from 11 connected platforms in Agent 365 (rolling out, completing December), Intune software compliance policy for Windows in public preview and Enterprise App Management automatic updates GA (15 Dec, status change), pure post-quantum TLS in Windows, Windows passwordless sign-in updates, and Windows IAKerb, remote lock, BitLocker TPM and PIN and Pluton Key Storage Provider. Copilot Code roadmap 571887 is unchanged (Rolling out)."),
 ("2026-12-16", "Run 12 (Parallel)", "Added 10 announcements from Ignite from a Parallel deep research run (pro processor), a monitor sweep, a status sweep and a follow-up sweep: Azure Boost (3 rows: every new VM series, 400 Gbps and Dnsv6 preview; Guest RDMA public preview; Compute Disk Cache and protected I/O), Azure Document Intelligence and Content Understanding (2 rows), Azure Linux 4 GA, Azure Databricks Genie integrations (2 rows), and two status changes: GitHub Copilot code review features GA (15 Dec) and Copilot Code moving to Rolling out on Microsoft 365 roadmap 571887 (16 Dec)."),
 ("2026-12-15", "Run 11 (Parallel)", "Added 9 announcements from Ignite, all from the Azure Storage Ignite 2026 roundup on the Azure Blog (9 Dec), found by a Parallel deep research run (pro processor), a monitor sweep and a status sweep: Azure Blob Storage Turbo tier and Blob over RDMA, Distributed Accelerator for Cloud Storage and agent state, Storage Discovery and Storage Actions, Azure Managed Lustre, Azure Data Lake Storage, Azure Disks, Azure Files, Azure NetApp Files and NAS assessment in Azure Catalyst. No preview-to-GA change dated after 14 December was confirmed on a public official page; Copilot Code GA is still not added."),
 ("2026-12-14", "Run 10 (Parallel)", "Added 10 announcements (9 from Ignite, 1 adjacent item from the Copilot Connectors November 2026 update) from a Parallel deep research run (ultra processor), a monitor sweep and a status sweep: Copilot compliant web search, Agent 365 tool governance for Copilot and Cowork (GA), Purview retention for Copilot memory and DLP updates, Copilot for government clouds, Copilot Studio memory GA and agent accounts in Frontier preview (9 Dec), Sentinel connector builder agent GA (8 Dec), Azure Elastic SAN Next Generation, Power BI semantic views, GitHub Copilot Fusion and Copilot connector write actions. Copilot Code GA (Message center MC1587361, 10 Dec) was not added because no public official page confirms it yet."),
 ("2026-12-08", "Run 9 (Parallel)", "Added 10 announcements from a Parallel deep research run (ultra processor), a monitor sweep and a status sweep: Foundry hosted agents on your own AKS in public preview (7 Dec), Copilot Code preview for Windows Insiders (4 Dec), people and org context in Work IQ, Azure Database for PostgreSQL (two rows), Azure Mv4 and Mbv4 VMs, Microsoft and SAP security and integration, Machine Configuration, the Azure Resource Manager MCP server and Azure App Service. Updated the Azure Workload Center row with limited preview regions and terms."),
 ("2026-12-07", "Run 8 (Parallel)", "Added 14 announcements (10 from Ignite, 4 adjacent items from the Fabric November feature summary and the December security roundup) from a Parallel deep research run (ultra processor), a monitor sweep and a status sweep: Azure SRE Agent (Grafana, CLI, Slack, connector triggers), Azure Arc portal updates, Azure IoT physical AI, Azure Local multitenancy and multi-GPU, Entra MCP firewall, agent lifecycle policies, PIM and Conditional Access policy plans, Perception risk reduction playbooks, Intune CIS audit, Fabric Dataflow Gen2, data agents and Data Engineering, and Microsoft Marketplace. No preview-to-GA change dated after 2 December was confirmed."),
 ("2026-12-02", "Run 7 (Parallel)", "Added 15 announcements (14 from Ignite, 1 adjacent partner offer) from a Parallel deep research run (ultra processor) and a monitor sweep: Azure Compute (VM adaptive placement, compute templates, AMD Venice and Ebsv6 VMs, Spot Plus and DT VMs, Compute Fleet and Bulk Actions, Metadata Security Protocol, ACI serverless sandboxes, confidential computing, Resiliency Manager, Compute Gallery Soft Delete and Windows Remote Recovery), GitHub Copilot in JetBrains, Copilot Studio, Logic Apps Automation, Defender zero-day threat intelligence and the Microsoft 365 E7 AI Activation Offer."),
 ("2026-12-01", "Run 6 (Parallel)", "Added 13 announcements (8 from Ignite, 5 adjacent items from the November Copilot feature roundup) from a Parallel deep research run (pro processor) and a monitor sweep: GitHub Copilot activity in Agent 365, Azure DocumentDB full-text search and scale, Foundry hosted agent egress controls GA, Microsoft Perception agent updates, Copilot Cowork GA in GCC, Copilot Workspaces updates, Teams call delegation and consecutive interpretation, admin-led Copilot onboarding, Insights Agent, HR Documents and Policies plugin and PowerPoint Brand Kit updates."),
 ("2026-11-30", "Run 5 (Parallel)", "Added 30 announcements from a Parallel deep research run (pro processor) and a monitor sweep: Azure Monitor, Microsoft Foundry (Dev Pack, Managed Compute, Insights, governance, safety and FinOps), Microsoft Purview, Windows 365, Azure Kubernetes Service and Fleet Manager, Azure Container Apps and Fabric Data Warehouse."),
 ("2026-11-24", "Run 4 (Parallel)", "Added 15 announcements and 3 status updates from a Parallel deep research run (pro processor) and a monitor sweep: Frontier Tuning, Business Applications in Work IQ GA, Foundry Toolboxes and voice agents, Azure Managed Redis, SharePoint content governance, Microsoft 365 Backup, Entra Backup and information barriers."),
 ("2026-11-23", "Run 3 (Parallel)", "Added 13 announcements from a Parallel deep research run (medium effort after high timed out) and a monitor sweep: Foundry Agent Service, Azure AI Gateway, API Management, Azure Functions, Intune, SharePoint, Edge for Business and Sentinel."),
 ("2026-11-23", "Run 2", "Added 11 announcements: Teams agent capabilities, Viva Engage and Power Platform. Ids and first_seen are now kept stable between runs."),
 ("2026-11-18", "Run 1 (first build)", "Created repo. Captured 120 announcements from the live news blog, Book of News and official Microsoft blogs, cross-checked with 3 Parallel test runs and 1 Parallel deep research run."),
 ("2026-11-18", "Format change", "Added verification, ignite_scope, secondary_source, licensing and status_category columns after reviewing the Parallel runs."),
 ("2026-11-18", "Format change", "Separated adjacent November partner and licensing items from Ignite stage announcements using ignite_scope."),
 ("2026-11-18", "Format change", "LLM.TXT now leads each line with status so a model or reader can filter GA from preview quickly."),
]

# Excel
wb = Workbook(); ws = wb.active; ws.title = "Announcements"
ws.append(FIELDS)
for r in rows: ws.append([r[k] for k in FIELDS])
hdr = Font(bold=True, color="FFFFFF"); fill = PatternFill("solid", fgColor="1F3864")
for c in ws[1]: c.font = hdr; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical="top")
widths = {"id":16,"title":45,"summary":70,"source_url":45,"secondary_source":35,"product_family":28,"product":24,"status":26,"availability":30,"licensing":30,"tags":28,"related":24}
for i, k in enumerate(FIELDS, 1):
    ws.column_dimensions[ws.cell(1, i).column_letter].width = widths.get(k, 18)
su = FIELDS.index("source_url") + 1
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    cell = row[su-1]; cell.hyperlink = cell.value; cell.font = Font(color="0563C1", underline="single")
t = Table(displayName="Announcements", ref=f"A1:{ws.cell(1,len(FIELDS)).column_letter}{len(rows)+1}")
t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True); ws.add_table(t)
ws.freeze_panes = "C2"

tax = json.load(open("taxonomy/taxonomy.json"))
s2 = wb.create_sheet("Taxonomy - products"); s2.append(["product_family","product","capability_areas"])
for fam in tax["dimensions"]["product_family"]["values"]:
    for p in fam["products"]: s2.append([fam["name"], p["name"], "; ".join(p.get("capability_areas", []))])
s3 = wb.create_sheet("Taxonomy - lookups"); s3.append(["dimension","value","definition"])
for dim, d in tax["dimensions"].items():
    if dim == "product_family": continue
    for v in d["values"]: s3.append([dim, v["name"], v.get("definition","")])
s4 = wb.create_sheet("Summary"); s4.append(["product_family","announcements","GA","Public preview","Frontier","Mixed","Other"])
for fam in FAM_ORDER:
    fr = [r for r in rows if r["product_family"] == fam]
    if not fr: continue
    sc = lambda k: sum(1 for r in fr if r["status_category"] == k)
    s4.append([fam, len(fr), sc("GA"), sc("Public preview"), sc("Frontier"), sc("Mixed"), len(fr)-sc("GA")-sc("Public preview")-sc("Frontier")-sc("Mixed")])
s4.append(["Total", len(rows)])
s5 = wb.create_sheet("Change log"); s5.append(["date","entry","detail"])
for c in CHANGELOG: s5.append(list(c))
s6 = wb.create_sheet("Sources"); s6.append(["source_url","announcements_citing"])
src = {}
for r in rows:
    for u in (r["source_url"], r["secondary_source"]):
        if u: src[u] = src.get(u, 0) + 1
for u, n in sorted(src.items(), key=lambda x: -x[1]): s6.append([u, n])
for sh in (s2, s3, s4, s5, s6):
    for c in sh[1]: c.font = hdr; c.fill = fill
    sh.auto_filter.ref = sh.dimensions; sh.freeze_panes = "A2"
    for col in sh.columns: sh.column_dimensions[col[0].column_letter].width = 40
wb.save("data/announcements.xlsx")

# LLM.TXT
L = [f"# Microsoft Ignite 2026 announcements (LLM.TXT)", f"# Event: 17-20 November 2026, San Francisco and online", f"# Built: {RUN_DATE} {RUN_TIME}. Announcements: {len(rows)}. Repo: {REPO}",
     "# Primary sources: https://news.microsoft.com/events/ignite/2026/live-news/ and https://news.microsoft.com/events/ignite/2026/book-of-news/",
     "# Line format: [STATUS] Title | availability | one-line summary | source URL | id",
     "# Status values: GA, Public preview, Private or limited preview, Preview (stage not stated), Frontier, Coming soon, Mixed, Licensing change, Retirement, Announced, Milestone",
     "# Items marked (adjacent) were published in November 2026 around Ignite but not on the Ignite stage.", ""]
for fam in FAM_ORDER:
    fr = [r for r in rows if r["product_family"] == fam]
    if not fr: continue
    L.append(f"## {fam} ({len(fr)})")
    for r in fr:
        adj = " (adjacent)" if r["ignite_scope"] != "Ignite 2026" else ""
        L.append(f"[{r['status_category']}] {r['title']}{adj} | {r['availability']} | {r['summary']} | {r['source_url']} | {r['id']}")
    L.append("")
open("LLM.TXT", "w").write("\n".join(L))
print(len(rows), "rows")
