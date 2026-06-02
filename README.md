# Commercial Charging Product Launch Simulator

I built this because commercial charging product requirements, customer discovery, launch documentation, engineering tradeoffs, and charging-system analytics needs more than a dashboard: it needs a decision artifact that connects source data, analysis, and next actions.

![Commercial Charging Product Launch Simulator](docs/images/dashboard.png)

## What this project is

This project is a ops for commercial charging product requirements, customer discovery, launch documentation, engineering tradeoffs, and charging-system analytics. It uses synthetic but workflow-shaped data to rank charging launch requirement-level risks and convert the output into stakeholder-ready recommendations.

## Data sources

- `entities.csv` - 36 charging launch requirement records
- `daily_metrics.csv` - 5,040 daily operating rows
- `source_events.csv` - 760 event, exception, QA, and stakeholder-request records
- `recommended_actions.csv` - 220 action candidates

## Analysis outputs

- `analysis/executive_findings.md`
- `analysis/analysis_plan.md`
- `analysis/sql_checks.sql`
- `analysis/outputs/priority_queue.csv`

## Recommendation

Use the priority queue to focus stakeholder attention on the charging launch requirement segments where performance upside, measurement risk, and operational readiness overlap.

## Run locally

```bash
python3 -m http.server 4173
```
