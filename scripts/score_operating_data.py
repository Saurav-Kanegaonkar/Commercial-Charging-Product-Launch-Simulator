import csv
import json
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "analysis" / "outputs"
ANALYSIS = ROOT / "analysis"
SEED = 4267
random.seed(SEED)


def clamp(value, low, high):
    return max(low, min(high, value))


def write_csv(path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def score_band(score):
    if score >= 78:
        return "Ready"
    if score >= 62:
        return "Watch"
    return "Blocked"


def money(value):
    return f"${value:,.0f}"


products = [
    {
        "product_id": "P01",
        "product_line": "Commercial DC fast charging",
        "hardware_offer": "Eight post highway and retail site",
        "primary_customer": "Fuel, retail, highway corridor, and fleet site hosts",
        "launch_stage": "Commercial pilot",
        "owner": "Product Management",
        "posts_per_site": 8,
        "target_power_kw": 250,
        "grid_dependency": "Utility transformer and demand charge review",
        "billing_model": "Paid public charging with site host pricing controls",
    },
    {
        "product_id": "P02",
        "product_line": "Commercial Level 2 charging",
        "hardware_offer": "Networked wall connector groups",
        "primary_customer": "Multifamily, workplace, hospitality, and parking operators",
        "launch_stage": "Scaling",
        "owner": "Energy Engineering",
        "posts_per_site": 12,
        "target_power_kw": 11,
        "grid_dependency": "Panel capacity and group power management",
        "billing_model": "Paid or amenity charging with monthly statements",
    },
    {
        "product_id": "P03",
        "product_line": "Autonomous fleet charging pilot",
        "hardware_offer": "Depot and robot charging readiness package",
        "primary_customer": "High utilization autonomous, robotics, and depot operators",
        "launch_stage": "Concept validation",
        "owner": "Advanced Programs",
        "posts_per_site": 16,
        "target_power_kw": 350,
        "grid_dependency": "High power interconnect, queue logic, and remote diagnostics",
        "billing_model": "Fleet operations cost center with utilization SLAs",
    },
]

segments = [
    ("Highway retail", "West", "P01", 8, 9.8, 97.9, 72, 5, 420, 81, 98.2, 6, "Very high"),
    ("Urban retail", "Northeast", "P01", 8, 8.4, 98.4, 69, 7, 360, 77, 97.6, 8, "High"),
    ("Regional fleet depot", "Southwest", "P01", 12, 7.1, 97.1, 61, 9, 510, 73, 96.9, 7, "High"),
    ("Workplace campus", "West", "P02", 18, 2.2, 96.8, 84, 2, 120, 87, 95.8, 12, "Medium"),
    ("Multifamily parking", "Southeast", "P02", 14, 1.7, 95.4, 65, 4, 80, 62, 93.7, 18, "High"),
    ("Hospitality destination", "Mountain", "P02", 10, 1.9, 96.2, 70, 3, 95, 66, 94.8, 16, "Medium"),
    ("Robot operations hub", "West", "P03", 20, 12.6, 94.5, 42, 11, 840, 68, 92.1, 5, "Very high"),
    ("Autonomous service depot", "South", "P03", 16, 10.4, 95.1, 47, 10, 760, 71, 93.4, 6, "High"),
]

sites = []
site_id = 1
for segment, region, product_id, chargers, sessions, uptime, install, utility_months, margin, connectivity, billing, sla, urgency in segments:
    for idx in range(1, 5):
        site_sessions = clamp(random.gauss(sessions, sessions * 0.12), 0.6, 15.0)
        site_uptime = clamp(random.gauss(uptime, 1.1), 88, 99.7)
        site_install = clamp(random.gauss(install, 10), 20, 98)
        site_connectivity = clamp(random.gauss(connectivity, 9), 30, 98)
        site_billing = clamp(random.gauss(billing, 2.8), 82, 99.8)
        site_margin = clamp(random.gauss(margin, margin * 0.18), 35, 1200)
        revenue = site_sessions * chargers * random.uniform(16, 28) * 365
        blocker = "None"
        if site_install < 55:
            blocker = "Utility design not approved"
        elif site_connectivity < 60:
            blocker = "Connectivity plan below launch threshold"
        elif site_billing < 92:
            blocker = "Payment and receipt telemetry incomplete"
        elif site_uptime < 95:
            blocker = "Service readiness needs proof"
        sites.append(
            {
                "site_id": f"S{site_id:03d}",
                "segment": segment,
                "region": region,
                "product_id": product_id,
                "charger_count": chargers,
                "sessions_per_post_day": round(site_sessions, 1),
                "uptime_pct": round(site_uptime, 1),
                "install_readiness_pct": round(site_install, 0),
                "utility_upgrade_months": max(1, int(random.gauss(utility_months, 1.2))),
                "power_margin_kw": round(site_margin, 0),
                "connectivity_score": round(site_connectivity, 0),
                "billing_success_pct": round(site_billing, 1),
                "service_sla_hours": max(2, int(random.gauss(sla, 3))),
                "customer_urgency": urgency,
                "annual_revenue_potential": round(revenue, 0),
                "launch_blocker": blocker,
            }
        )
        site_id += 1

research_themes = [
    ("Site owner", "Wants a clear payback model before committing capital", "ROI estimate and pricing controls", "Commercial doc"),
    ("Installer", "Needs checklist clarity before commissioning", "Installer handoff checklist", "Launch ops"),
    ("Fleet operator", "Needs uptime and queue predictability during shift change", "Stalls upon arrival forecast", "Product feature"),
    ("Property manager", "Needs billing and monthly statement confidence", "Paid charging statement view", "Portal feature"),
    ("Energy engineer", "Needs load sharing and panel constraints documented", "Power management calculator", "Technical requirement"),
    ("Service lead", "Needs remote diagnostics and parts plan before launch", "Service readiness runbook", "Launch ops"),
    ("Driver support", "Needs non-member payment issues reduced", "Payment troubleshooting flow", "Support feature"),
    ("Program manager", "Needs launch blockers visible before demo", "Launch gate dashboard", "Operating cadence"),
]

customer_research = []
for i in range(1, 49):
    segment, region, product_id, *_ = random.choice(segments)
    persona, pain, ask, surface = random.choice(research_themes)
    evidence = clamp(random.gauss(73, 14), 35, 98)
    frequency = random.randint(2, 13)
    customer_research.append(
        {
            "interview_id": f"INT{i:03d}",
            "segment": segment,
            "persona": persona,
            "product_id": product_id,
            "pain_point": pain,
            "evidence_strength": round(evidence, 0),
            "mentions": frequency,
            "requested_capability": ask,
            "prd_surface": surface,
            "pm_decision": "Add to launch scope" if evidence >= 78 and frequency >= 6 else "Validate in next discovery sprint",
        }
    )

requirement_templates = [
    ("Pricing controls", "Customer discovery", "Commercial portal", 54, "Product Management"),
    ("Public map visibility", "Customer discovery", "Navigation data", 47, "Software"),
    ("Live stall availability", "Telemetry", "Charging session events", 68, "Software"),
    ("Remote diagnostics event stream", "Service ops", "Network operations signal", 72, "Service Engineering"),
    ("Installer completion checklist", "Field pilot", "Commissioning workflow", 38, "Energy Engineering"),
    ("Power management setup evidence", "Technical doc", "Local site configuration", 58, "Energy Engineering"),
    ("Payment authorization telemetry", "Support cases", "Billing and receipt events", 63, "Payments"),
    ("Launch demo script", "Program review", "Demo environment", 29, "Product Management"),
    ("Site host ROI model", "Sales discovery", "Utilization and rate assumptions", 52, "Commercial Ops"),
    ("Service SLA exception report", "Service ops", "Ticket and uptime data", 61, "Service Engineering"),
    ("Non-member charging support path", "Support cases", "App and payment telemetry", 64, "Customer Support"),
    ("Utility upgrade risk tracker", "Program review", "Interconnect milestone data", 56, "Program Management"),
]

requirements = []
req_id = 1
for product in products:
    for name, source, dependency, base_complexity, owner in requirement_templates:
        evidence = clamp(random.gauss(72, 15), 25, 98)
        impact = clamp(random.gauss(76, 13), 35, 99)
        complexity = clamp(random.gauss(base_complexity, 14), 15, 95)
        readiness = clamp(0.42 * evidence + 0.4 * impact + 0.18 * (100 - complexity), 20, 99)
        risk = clamp(100 - readiness + complexity * 0.22 + random.uniform(-6, 8), 10, 95)
        if readiness >= 76 and complexity <= 68:
            decision = "Ship in launch scope"
        elif evidence >= 72 and risk >= 52:
            decision = "Escalate tradeoff"
        elif evidence < 55:
            decision = "Hold for more discovery"
        else:
            decision = "Pilot behind launch flag"
        requirements.append(
            {
                "requirement_id": f"REQ{req_id:03d}",
                "product_id": product["product_id"],
                "product_line": product["product_line"],
                "requirement": name,
                "source_signal": source,
                "dependency": dependency,
                "customer_evidence_score": round(evidence, 0),
                "engineering_complexity": round(complexity, 0),
                "launch_impact": round(impact, 0),
                "readiness_score": round(readiness, 0),
                "risk_score": round(risk, 0),
                "decision": decision,
                "owner": owner,
                "demo_status": random.choice(["Ready", "Needs sample data", "Needs hardware stub", "Needs runbook"]),
            }
        )
        req_id += 1

gate_names = [
    ("Requirements clarity", 0.22),
    ("Customer evidence", 0.2),
    ("Engineering dependency closure", 0.18),
    ("Telemetry and metrics readiness", 0.16),
    ("Service and support readiness", 0.14),
    ("Launch docs and demo readiness", 0.1),
]

launch_gates = []
for product in products:
    product_reqs = [r for r in requirements if r["product_id"] == product["product_id"]]
    product_sites = [s for s in sites if s["product_id"] == product["product_id"]]
    avg_req = sum(r["readiness_score"] for r in product_reqs) / len(product_reqs)
    avg_install = sum(s["install_readiness_pct"] for s in product_sites) / len(product_sites)
    avg_connectivity = sum(s["connectivity_score"] for s in product_sites) / len(product_sites)
    avg_uptime = sum(s["uptime_pct"] for s in product_sites) / len(product_sites)
    for gate, weight in gate_names:
        base = {
            "Requirements clarity": avg_req,
            "Customer evidence": sum(r["customer_evidence_score"] for r in product_reqs) / len(product_reqs),
            "Engineering dependency closure": 100 - sum(r["engineering_complexity"] for r in product_reqs) / len(product_reqs),
            "Telemetry and metrics readiness": avg_connectivity * 0.55 + avg_uptime * 0.45,
            "Service and support readiness": avg_uptime * 0.7 + avg_connectivity * 0.3,
            "Launch docs and demo readiness": avg_req * 0.65 + avg_install * 0.35,
        }[gate]
        score = clamp(random.gauss(base, 6), 25, 98)
        launch_gates.append(
            {
                "product_id": product["product_id"],
                "product_line": product["product_line"],
                "gate": gate,
                "weight": weight,
                "score": round(score, 0),
                "status": score_band(score),
                "risk_note": "Needs launch owner" if score < 62 else "Monitor in weekly review" if score < 78 else "Ready for demo evidence",
            }
        )

metric_templates = [
    ("Sessions per post per day", "Average completed charging sessions divided by installed posts", "Charging session events", "Demand and site host ROI"),
    ("Uptime percent", "Online and available minutes divided by total site minutes", "Network operations events", "Reliability promise"),
    ("Billing success percent", "Paid sessions with authorization, receipt, and settlement complete", "Payment and receipt logs", "Paid charging launch gate"),
    ("Connectivity score", "Weighted signal quality, gateway health, and charger data freshness", "Commissioning and device telemetry", "Commercial wall connector readiness"),
    ("Service SLA hours", "Median time from fault detection to service action", "Ticket and remote diagnostics logs", "Support readiness"),
    ("Power margin kW", "Available site capacity after expected charging load", "Utility and panel capacity review", "Engineering tradeoff"),
    ("Demo readiness", "Percent of required flows with seeded data and assigned presenter", "Program demo checklist", "Internal demo planning"),
    ("Customer evidence strength", "Weighted discovery mentions and persona coverage", "Research notes", "PRD priority"),
]

telemetry_metrics = []
for i, (name, definition, source, use) in enumerate(metric_templates, 1):
    for product in products:
        readiness = clamp(random.gauss(77, 13), 38, 98)
        quality = clamp(random.gauss(82, 9), 45, 99)
        gap = "No blocking gap"
        if readiness < 62:
            gap = "Backfill source ownership and metric definition"
        elif quality < 74:
            gap = "Add validation checks before launch readout"
        telemetry_metrics.append(
            {
                "metric_id": f"M{i:02d}-{product['product_id']}",
                "metric_name": name,
                "product_id": product["product_id"],
                "product_line": product["product_line"],
                "definition": definition,
                "source_system": source,
                "readiness_score": round(readiness, 0),
                "quality_score": round(quality, 0),
                "launch_use": use,
                "gap": gap,
            }
        )

product_gate_scores = {}
for product in products:
    gates = [g for g in launch_gates if g["product_id"] == product["product_id"]]
    weighted = sum(g["score"] * g["weight"] for g in gates) / sum(g["weight"] for g in gates)
    product_gate_scores[product["product_id"]] = round(weighted, 1)

launch_queue = []
for product in products:
    product_sites = [s for s in sites if s["product_id"] == product["product_id"]]
    product_reqs = [r for r in requirements if r["product_id"] == product["product_id"]]
    metric_rows = [m for m in telemetry_metrics if m["product_id"] == product["product_id"]]
    avg_site_revenue = sum(s["annual_revenue_potential"] for s in product_sites) / len(product_sites)
    avg_install = sum(s["install_readiness_pct"] for s in product_sites) / len(product_sites)
    avg_connectivity = sum(s["connectivity_score"] for s in product_sites) / len(product_sites)
    req_risk = sum(r["risk_score"] for r in product_reqs) / len(product_reqs)
    metric_quality = sum(m["quality_score"] for m in metric_rows) / len(metric_rows)
    readiness = product_gate_scores[product["product_id"]]
    blocker_count = sum(1 for s in product_sites if s["launch_blocker"] != "None")
    priority = clamp((100 - readiness) * 0.34 + req_risk * 0.28 + (100 - avg_install) * 0.16 + (100 - metric_quality) * 0.1 + blocker_count * 3.5 + avg_site_revenue / 65000, 0, 100)
    launch_queue.append(
        {
            "product_id": product["product_id"],
            "product_line": product["product_line"],
            "launch_stage": product["launch_stage"],
            "launch_readiness_score": readiness,
            "priority_score": round(priority, 1),
            "avg_install_readiness_pct": round(avg_install, 0),
            "avg_connectivity_score": round(avg_connectivity, 0),
            "avg_metric_quality": round(metric_quality, 0),
            "open_site_blockers": blocker_count,
            "modeled_annual_revenue": round(avg_site_revenue * len(product_sites), 0),
            "recommended_next_move": "Run executive tradeoff review" if priority >= 58 else "Prepare demo and launch docs" if readiness >= 72 else "Close launch evidence gaps",
        }
    )

requirement_tradeoffs = sorted(requirements, key=lambda row: (row["risk_score"], row["launch_impact"]), reverse=True)[:14]
customer_summary = []
for segment, *_ in segments:
    rows = [r for r in customer_research if r["segment"] == segment]
    if not rows:
        continue
    top_request = max(rows, key=lambda r: (int(r["mentions"]), int(r["evidence_strength"])))
    customer_summary.append(
        {
            "segment": segment,
            "interviews": len(rows),
            "avg_evidence_strength": round(sum(int(r["evidence_strength"]) for r in rows) / len(rows), 0),
            "top_pain_point": top_request["pain_point"],
            "requested_capability": top_request["requested_capability"],
            "pm_decision": top_request["pm_decision"],
        }
    )

metric_quality_queue = sorted(
    telemetry_metrics,
    key=lambda row: (100 - row["readiness_score"], 100 - row["quality_score"]),
    reverse=True,
)[:12]

recommended_actions = []
for idx, row in enumerate(sorted(launch_queue, key=lambda item: item["priority_score"], reverse=True), 1):
    recommended_actions.append(
        {
            "action_id": f"ACT{idx:03d}",
            "product_line": row["product_line"],
            "action": row["recommended_next_move"],
            "owner": "Product Management" if idx == 1 else "Energy Engineering" if idx == 2 else "Program Management",
            "effort": random.choice(["S", "M", "L"]),
            "expected_launch_impact": random.choice(["Reduce launch risk", "Improve demo readiness", "Clarify customer commitment"]),
            "due_in_weeks": random.randint(1, 4),
        }
    )

summary = {
    "seed": SEED,
    "products": len(products),
    "sites": len(sites),
    "requirements": len(requirements),
    "interviews": len(customer_research),
    "metrics": len(telemetry_metrics),
    "avg_launch_readiness": round(sum(row["launch_readiness_score"] for row in launch_queue) / len(launch_queue), 1),
    "blocked_gates": sum(1 for gate in launch_gates if gate["status"] == "Blocked"),
    "watch_gates": sum(1 for gate in launch_gates if gate["status"] == "Watch"),
    "top_product": max(launch_queue, key=lambda row: row["priority_score"])["product_line"],
    "modeled_revenue": round(sum(row["modeled_annual_revenue"] for row in launch_queue), 0),
}

app_payload = {
    "summary": summary,
    "products": products,
    "sites": sites,
    "launch_queue": sorted(launch_queue, key=lambda row: row["priority_score"], reverse=True),
    "launch_gates": launch_gates,
    "requirement_tradeoffs": requirement_tradeoffs,
    "customer_summary": sorted(customer_summary, key=lambda row: row["avg_evidence_strength"], reverse=True),
    "metric_quality_queue": metric_quality_queue,
    "recommended_actions": recommended_actions,
}

write_csv(DATA / "products.csv", products, list(products[0].keys()))
write_csv(DATA / "sites.csv", sites, list(sites[0].keys()))
write_csv(DATA / "customer_research.csv", customer_research, list(customer_research[0].keys()))
write_csv(DATA / "requirements.csv", requirements, list(requirements[0].keys()))
write_csv(DATA / "launch_gates.csv", launch_gates, list(launch_gates[0].keys()))
write_csv(DATA / "telemetry_metrics.csv", telemetry_metrics, list(telemetry_metrics[0].keys()))
write_csv(DATA / "recommended_actions.csv", recommended_actions, list(recommended_actions[0].keys()))
write_csv(OUTPUTS / "launch_readiness_queue.csv", app_payload["launch_queue"], list(app_payload["launch_queue"][0].keys()))
write_csv(OUTPUTS / "requirement_tradeoffs.csv", requirement_tradeoffs, list(requirement_tradeoffs[0].keys()))
write_csv(OUTPUTS / "customer_discovery_summary.csv", customer_summary, list(customer_summary[0].keys()))
write_csv(OUTPUTS / "metric_quality_queue.csv", metric_quality_queue, list(metric_quality_queue[0].keys()))

(OUTPUTS / "app_payload.json").write_text(json.dumps(app_payload, indent=2) + "\n")
(OUTPUTS / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

(DATA / "README.md").write_text(
    """# Data Sources

All datasets are deterministic synthetic data generated for a public commercial charging product management portfolio artifact. The structure is modeled on common commercial charging launch workflows: site host discovery, charger installation readiness, utility and panel constraints, uptime, billing, remote diagnostics, customer support, demo preparation, and launch gate reviews.

- `products.csv`: Commercial charging product lines, launch stage, customer type, hardware offer, and core dependency.
- `sites.csv`: Synthetic site-level operating assumptions for utilization, uptime, install readiness, connectivity, billing, support SLA, revenue potential, and blockers.
- `customer_research.csv`: Synthetic discovery notes summarized as persona, pain point, evidence strength, requested capability, and PM decision.
- `requirements.csv`: PRD-style requirement backlog with evidence, engineering complexity, launch impact, decision, owner, and demo status.
- `launch_gates.csv`: Product line launch gates for requirements, customer evidence, engineering dependencies, telemetry, service readiness, and demo readiness.
- `telemetry_metrics.csv`: Metric definitions, source systems, readiness scores, quality scores, launch use, and gaps.
- `recommended_actions.csv`: Owner-ready actions generated from the launch readiness scorecard.

The data does not represent real customer sites, charging sessions, company performance, proprietary hardware, or private launch plans.
"""
)

(ANALYSIS / "analysis_plan.md").write_text(
    f"""# Analysis Plan

1. Generate deterministic synthetic product, site, customer discovery, requirement, launch gate, and telemetry datasets with seed `{SEED}`.
2. Score each product line on launch readiness using weighted gates for requirements clarity, customer evidence, engineering closure, telemetry readiness, service readiness, and demo readiness.
3. Rank requirements by customer evidence, launch impact, engineering complexity, and risk so tradeoffs are explicit.
4. Summarize customer discovery themes by segment and identify the next PM decision.
5. Queue metric gaps that would weaken launch readouts or internal demos.
6. Convert the top blockers into owner-ready actions for product, engineering, service, and program review.

Current generated summary:

- Product lines modeled: {summary['products']}
- Synthetic sites modeled: {summary['sites']}
- PRD-style requirements: {summary['requirements']}
- Discovery interviews: {summary['interviews']}
- Average launch readiness: {summary['avg_launch_readiness']}/100
- Blocked launch gates: {summary['blocked_gates']}
- Watch launch gates: {summary['watch_gates']}
- Highest-priority product line: {summary['top_product']}
"""
)

(ANALYSIS / "executive_findings.md").write_text(
    f"""# Executive Findings

## What I Analyzed

I modeled a commercial charging launch workflow across {summary['products']} product lines, {summary['sites']} synthetic sites, {summary['requirements']} PRD-style requirements, {summary['interviews']} customer discovery notes, and {summary['metrics']} launch telemetry metrics.

## Findings

- Average launch readiness is {summary['avg_launch_readiness']}/100 across the modeled portfolio.
- The highest-priority product line is {summary['top_product']}, driven by launch blockers, engineering dependency risk, and revenue potential.
- The model flags {summary['blocked_gates']} blocked launch gates and {summary['watch_gates']} watch gates before a confident launch readout.
- The modeled annual revenue pool across synthetic launch candidates is {money(summary['modeled_revenue'])}.

## Recommendation

Use the launch readiness queue to run the product review, use the requirement tradeoff table to decide what ships in launch scope, and use the metric quality queue to close gaps before internal demos or external launch documentation.
"""
)

(ANALYSIS / "sql_checks.sql").write_text(
    """-- SQL checks for a commercial charging launch readiness artifact.
-- These checks mirror the generated CSV outputs and are written in portable SQL style.

-- 1. Product lines with blocked or watch launch gates.
select
  product_line,
  gate,
  score,
  status,
  risk_note
from launch_gates
where status in ('Blocked', 'Watch')
order by score asc;

-- 2. Requirement tradeoffs that need PM or engineering escalation.
select
  product_line,
  requirement,
  customer_evidence_score,
  engineering_complexity,
  launch_impact,
  risk_score,
  decision,
  owner
from requirements
where decision in ('Escalate tradeoff', 'Pilot behind launch flag')
order by risk_score desc, launch_impact desc;

-- 3. Site launch blockers by product line and segment.
select
  product_id,
  segment,
  count(*) as blocked_sites,
  avg(install_readiness_pct) as avg_install_readiness,
  avg(connectivity_score) as avg_connectivity_score,
  avg(billing_success_pct) as avg_billing_success
from sites
where launch_blocker <> 'None'
group by product_id, segment
order by blocked_sites desc;

-- 4. Metrics that should not be used for launch decisions until remediated.
select
  product_line,
  metric_name,
  readiness_score,
  quality_score,
  source_system,
  gap
from telemetry_metrics
where readiness_score < 70 or quality_score < 78
order by readiness_score asc, quality_score asc;
"""
)

(ROOT / "data_dictionary.md").write_text(
    """# Data Dictionary

| Table | Grain | Purpose |
|---|---|---|
| `data/products.csv` | Product line | Commercial charging product offer, customer, launch stage, owner, dependency, and billing model. |
| `data/sites.csv` | Synthetic site | Utilization, uptime, install readiness, utility timing, power margin, connectivity, billing, support SLA, urgency, revenue potential, and blocker. |
| `data/customer_research.csv` | Discovery note | Persona, pain point, evidence strength, mentions, requested capability, PRD surface, and PM decision. |
| `data/requirements.csv` | Requirement | PRD-style requirement, source signal, dependency, evidence, complexity, impact, risk, decision, owner, and demo status. |
| `data/launch_gates.csv` | Product line gate | Weighted launch readiness gates and status. |
| `data/telemetry_metrics.csv` | Metric | Definition, source system, readiness, quality, launch use, and gap. |
| `data/recommended_actions.csv` | Action | Owner-ready next moves generated from the launch readiness scorecard. |
| `analysis/outputs/launch_readiness_queue.csv` | Product line | Ranked product launch queue with readiness, blockers, metric quality, and next move. |
| `analysis/outputs/requirement_tradeoffs.csv` | Requirement | Highest-risk requirement tradeoffs for PM review. |
| `analysis/outputs/customer_discovery_summary.csv` | Customer segment | Discovery summary by segment. |
| `analysis/outputs/metric_quality_queue.csv` | Metric | Telemetry gaps that could weaken launch decisions. |
| `analysis/outputs/app_payload.json` | Artifact payload | Static data payload consumed by the web app. |
"""
)

print(json.dumps(summary, indent=2))
