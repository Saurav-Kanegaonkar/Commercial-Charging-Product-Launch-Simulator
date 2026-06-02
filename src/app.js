const state = {
  payload: null,
  product: "all",
  view: "cockpit",
};

const fmt = new Intl.NumberFormat("en-US");
const currency = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0,
});

function productName(productId) {
  const product = state.payload.products.find((item) => item.product_id === productId);
  return product ? product.product_line : productId;
}

function filtered(rows) {
  if (state.product === "all") return rows;
  return rows.filter((row) => row.product_id === state.product);
}

function scoreClass(score) {
  if (score >= 78) return "good";
  if (score >= 62) return "watch";
  return "blocked";
}

function setText(id, value) {
  document.getElementById(id).textContent = value;
}

function renderKpis() {
  const summary = state.payload.summary;
  const queue = filtered(state.payload.launch_queue);
  const gates = filtered(state.payload.launch_gates);
  const sites = filtered(state.payload.sites);
  const requirements = filtered(state.payload.requirement_tradeoffs);
  const readiness = queue.length
    ? queue.reduce((total, row) => total + row.launch_readiness_score, 0) / queue.length
    : summary.avg_launch_readiness;
  const blocked = gates.filter((gate) => gate.status === "Blocked").length;
  const revenue = queue.reduce((total, row) => total + row.modeled_annual_revenue, 0);
  const blockerSites = sites.filter((site) => site.launch_blocker !== "None").length;

  const cards = [
    ["Launch readiness", `${readiness.toFixed(1)}/100`, `${blocked} blocked gates`, readiness],
    ["Modeled revenue pool", currency.format(revenue || summary.modeled_revenue), "synthetic annual run rate", 82],
    ["PRD tradeoffs", fmt.format(requirements.length), "highest-risk requirements", 68],
    ["Site blockers", fmt.format(blockerSites), "need owner follow-up", blockerSites > 4 ? 54 : 78],
  ];

  document.getElementById("kpiGrid").innerHTML = cards
    .map(
      ([label, value, note, score]) => `
        <article class="kpi-card ${scoreClass(score)}">
          <span>${label}</span>
          <strong>${value}</strong>
          <em>${note}</em>
        </article>
      `
    )
    .join("");
}

function renderCockpit() {
  const queue = filtered(state.payload.launch_queue);
  const gates = filtered(state.payload.launch_gates);
  setText("queueCount", `${queue.length} lines`);
  setText("gateCount", `${gates.length} gates`);
  setText(
    "cockpitSummary",
    queue.length
      ? `${queue[0].product_line} is the highest priority because readiness, blockers, and revenue potential overlap.`
      : "No launch lines selected."
  );

  document.getElementById("launchQueue").innerHTML = queue
    .map(
      (row) => `
        <tr>
          <td><strong>${row.product_line}</strong><span>${row.launch_stage}</span></td>
          <td><b class="${scoreClass(row.launch_readiness_score)}">${row.launch_readiness_score}/100</b></td>
          <td>${row.priority_score}</td>
          <td>${row.open_site_blockers}</td>
          <td>${row.recommended_next_move}</td>
        </tr>
      `
    )
    .join("");

  document.getElementById("gateList").innerHTML = gates
    .sort((a, b) => a.score - b.score)
    .map(
      (gate) => `
        <div class="gate-row">
          <div>
            <strong>${gate.gate}</strong>
            <span>${gate.product_line}</span>
          </div>
          <div class="meter" aria-label="${gate.score} out of 100">
            <i style="width:${gate.score}%"></i>
          </div>
          <b class="${scoreClass(gate.score)}">${gate.status}</b>
        </div>
      `
    )
    .join("");
}

function renderRequirements() {
  const rows = filtered(state.payload.requirement_tradeoffs);
  document.getElementById("tradeoffGrid").innerHTML = rows
    .map(
      (row) => `
        <article class="tradeoff-card ${scoreClass(100 - row.risk_score)}">
          <div class="card-topline">
            <span>${row.product_line}</span>
            <b>${row.risk_score} risk</b>
          </div>
          <h3>${row.requirement}</h3>
          <dl>
            <div><dt>Evidence</dt><dd>${row.customer_evidence_score}</dd></div>
            <div><dt>Impact</dt><dd>${row.launch_impact}</dd></div>
            <div><dt>Complexity</dt><dd>${row.engineering_complexity}</dd></div>
          </dl>
          <p>${row.decision}</p>
          <footer>${row.owner} | ${row.demo_status}</footer>
        </article>
      `
    )
    .join("");
}

function renderDiscovery() {
  const discovery = state.payload.customer_summary;
  const productSegments = state.product === "all"
    ? discovery
    : discovery.filter((row) => {
        const matchingSites = state.payload.sites.filter((site) => site.product_id === state.product);
        return matchingSites.some((site) => site.segment === row.segment);
      });
  const actions = state.product === "all"
    ? state.payload.recommended_actions
    : state.payload.recommended_actions.filter((action) => action.product_line === productName(state.product));

  setText("discoveryCount", `${productSegments.length} segments`);
  setText("discoverySummary", `${productSegments.length} customer segments feed launch scope, demo prep, and PRD decisions.`);

  document.getElementById("discoveryList").innerHTML = productSegments
    .map(
      (row) => `
        <div class="discovery-row">
          <div>
            <strong>${row.segment}</strong>
            <span>${row.top_pain_point}</span>
          </div>
          <b>${row.avg_evidence_strength}</b>
          <p>${row.requested_capability}</p>
        </div>
      `
    )
    .join("");

  document.getElementById("actionList").innerHTML = actions
    .map(
      (action) => `
        <div class="action-row">
          <span>${action.owner}</span>
          <strong>${action.action}</strong>
          <p>${action.product_line}</p>
          <b>${action.due_in_weeks} week run</b>
        </div>
      `
    )
    .join("");
}

function renderEvidence() {
  const metrics = filtered(state.payload.metric_quality_queue);
  const sites = filtered(state.payload.sites)
    .filter((site) => site.launch_blocker !== "None")
    .sort((a, b) => a.install_readiness_pct - b.install_readiness_pct)
    .slice(0, 10);

  setText("metricCount", `${metrics.length} metrics`);
  setText("siteCount", `${sites.length} sites`);

  document.getElementById("metricQueue").innerHTML = metrics
    .map(
      (metric) => `
        <tr>
          <td><strong>${metric.metric_name}</strong><span>${metric.product_line}</span></td>
          <td>${metric.readiness_score}</td>
          <td>${metric.quality_score}</td>
          <td>${metric.gap}</td>
        </tr>
      `
    )
    .join("");

  document.getElementById("siteList").innerHTML = sites
    .map(
      (site) => `
        <div class="site-row">
          <div>
            <strong>${site.site_id} | ${site.segment}</strong>
            <span>${site.launch_blocker}</span>
          </div>
          <dl>
            <div><dt>Install</dt><dd>${site.install_readiness_pct}%</dd></div>
            <div><dt>Signal</dt><dd>${site.connectivity_score}</dd></div>
            <div><dt>Billing</dt><dd>${site.billing_success_pct}%</dd></div>
          </dl>
        </div>
      `
    )
    .join("");
}

function render() {
  renderKpis();
  renderCockpit();
  renderRequirements();
  renderDiscovery();
  renderEvidence();
}

function wireControls() {
  const productFilter = document.getElementById("productFilter");
  state.payload.products.forEach((product) => {
    const option = document.createElement("option");
    option.value = product.product_id;
    option.textContent = product.product_line;
    productFilter.appendChild(option);
  });
  productFilter.addEventListener("change", (event) => {
    state.product = event.target.value;
    render();
  });

  document.querySelectorAll(".tab").forEach((button) => {
    button.addEventListener("click", () => {
      state.view = button.dataset.view;
      document.querySelectorAll(".tab").forEach((tab) => tab.classList.toggle("active", tab === button));
      document.querySelectorAll(".view").forEach((view) => view.classList.toggle("active", view.id === state.view));
    });
  });
}

async function init() {
  const response = await fetch("analysis/outputs/app_payload.json");
  state.payload = await response.json();
  setText("portfolioStatus", `${state.payload.summary.avg_launch_readiness}/100 readiness`);
  wireControls();
  render();
}

init().catch((error) => {
  document.body.innerHTML = `<main class="app-shell"><section class="panel"><h1>Unable to load artifact data</h1><p>${error.message}</p></section></main>`;
});
