-- SQL checks for a commercial charging launch readiness artifact.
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
