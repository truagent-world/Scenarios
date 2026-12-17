# TruAgent Scenarios

**Runnable `schema_version: "3.0"` scenario packages and starter template for [TruAgent](https://github.com/truagent-world).**

Part of [TruAgent](https://github.com/truagent-world) · [Website](https://truagent-world.github.io/) · [Handbook](https://github.com/truagent-world/Handbook)

Each package is a self-contained world containing `scenario.json`, a `world/` directory (seed data, public/private files, and optional `handler.py`), plus optional `cases/`, `events/`, `reports/`, `scripts/`, or `examples/` directories. Packages are validated and executed by [TruLab](https://github.com/truagent-world/TruLab).

## Packages

| Package | Domain / Source | Guide |
| --- | --- | --- |
| [`openlibrary_sampled/`](./openlibrary_sampled/) | Library cataloging & moderation — sampled from Open Library API and GitHub Issues | [Open Library](https://github.com/truagent-world/Handbook/blob/main/scenarios/openlibrary_sampled.md) |
| [`tau_retail_fulfillment/`](./tau_retail_fulfillment/) | Retail support & order fulfillment — sampled from `sierra-research/tau-bench` (τ-retail) | [Retail Operations](https://github.com/truagent-world/Handbook/blob/main/scenarios/tau_retail_fulfillment.md) |
| [`science_virtual_lab/`](./science_virtual_lab/) | Scientific collaboration — Virtual Lab workflow on ScienceAgentBench & DKPES | [Scientific Research](https://github.com/truagent-world/Handbook/blob/main/scenarios/science_virtual_lab.md) |
| [`cooperbench/`](./cooperbench/) | Software engineering — CooperBench Git collaboration task on `pallets/jinja` | [CooperBench](https://github.com/truagent-world/Handbook/blob/main/scenarios/cooperbench.md) |
| [`scenario_template/`](./scenario_template/) | Starter template — L1 declarative SQLite/files plus L2 `WorldHandler` reference | [Scenario Template](https://github.com/truagent-world/Handbook/blob/main/scenarios/scenario_template.md) |

## Quick Usage

Place this repository beside [TruLab](https://github.com/truagent-world/TruLab) (`../Scenarios`), or set `TRULAB_SCENARIOS_DIR`:

```bash
trulab validate ./openlibrary_sampled --resolved        # Validate structure & Core IR
trulab world validate-handler ./openlibrary_sampled     # Validate L2 WorldHandler (if present)
trulab run DemoRun --scenario openlibrary_sampled \
  --non-interactive --idle-timeout 30 --duration 600
```

See [Scenarios Overview](https://github.com/truagent-world/Handbook/blob/main/scenarios/README.md) and [Scenario Contract](https://github.com/truagent-world/Handbook/blob/main/reference/scenario-contract.md) for package authoring details.
