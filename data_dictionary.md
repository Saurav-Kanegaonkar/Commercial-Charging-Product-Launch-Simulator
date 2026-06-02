# Data Dictionary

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
