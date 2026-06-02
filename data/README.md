# Data Sources

All datasets are deterministic synthetic data generated for a public commercial charging product management portfolio artifact. The structure is modeled on common commercial charging launch workflows: site host discovery, charger installation readiness, utility and panel constraints, uptime, billing, remote diagnostics, customer support, demo preparation, and launch gate reviews.

- `products.csv`: Commercial charging product lines, launch stage, customer type, hardware offer, and core dependency.
- `sites.csv`: Synthetic site-level operating assumptions for utilization, uptime, install readiness, connectivity, billing, support SLA, revenue potential, and blockers.
- `customer_research.csv`: Synthetic discovery notes summarized as persona, pain point, evidence strength, requested capability, and PM decision.
- `requirements.csv`: PRD-style requirement backlog with evidence, engineering complexity, launch impact, decision, owner, and demo status.
- `launch_gates.csv`: Product line launch gates for requirements, customer evidence, engineering dependencies, telemetry, service readiness, and demo readiness.
- `telemetry_metrics.csv`: Metric definitions, source systems, readiness scores, quality scores, launch use, and gaps.
- `recommended_actions.csv`: Owner-ready actions generated from the launch readiness scorecard.

The data does not represent real customer sites, charging sessions, company performance, proprietary hardware, or private launch plans.
