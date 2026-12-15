# TruAgent Scenarios

This repository hosts runnable `schema_version: "3.0"` scenario packages and the starter template for the **TruAgent** ecosystem. Each package is a self-contained world with its scenario definition, seed data, and supporting files, executed by the [TruLab](https://github.com/truagent-world/TruLab) core kernel.

## Scenario Packages

| Package | Domain / Source | Full Guide & Architecture |
| --- | --- | --- |
| [`openlibrary_sampled/`](./openlibrary_sampled/) | Library cataloging & community moderation — sampled from the Open Library API and paired GitHub Issues | [`openlibrary_sampled.md`](https://github.com/truagent-world/Documentation/blob/main/scenarios/openlibrary_sampled.md) |
| [`tau_retail_fulfillment/`](./tau_retail_fulfillment/) | Retail customer support & order fulfillment — sampled from `sierra-research/tau-bench` (τ-retail) | [`tau_retail_fulfillment.md`](https://github.com/truagent-world/Documentation/blob/main/scenarios/tau_retail_fulfillment.md) |
| [`science_virtual_lab/`](./science_virtual_lab/) | Computational drug discovery & scientific collaboration — Virtual Lab workflow on ScienceAgentBench (ICLR 2025, Instances #5–#8) and the DKPES dataset | [`science_virtual_lab.md`](https://github.com/truagent-world/Documentation/blob/main/scenarios/science_virtual_lab.md) |
| [`cooperbench/`](./cooperbench/) | Software engineering & developer collaboration — CooperBench task on `pallets/jinja` internationalization features | [`cooperbench.md`](https://github.com/truagent-world/Documentation/blob/main/scenarios/cooperbench.md) |
| [`scenario_template/`](./scenario_template/) | Starter template — TruLab two-layer reference scenario (L1 codeless SQLite and controlled files, L2 domain handler) | [`scenario_template.md`](https://github.com/truagent-world/Documentation/blob/main/scenarios/scenario_template.md) |

Each guide in [Documentation](https://github.com/truagent-world/Documentation/tree/main/scenarios) includes the scenario walkthrough and architecture diagram. Inside a package you will typically find `scenario.json`, a `world/` directory with seed data, public/private files, and an optional `handler.py`, plus supporting `events/`, `reports/`, `scripts/`, or `examples/` directories.

## Quick Usage with TruLab

```bash
# Validate package structure, references, and data bindings
trulab validate ./openlibrary_sampled --resolved

# Validate the custom world handler (for packages that ship one)
trulab world validate-handler ./openlibrary_sampled

# Import the package into TruLab
trulab scenario import ./openlibrary_sampled

# Run a demo session with the imported scenario
trulab run DemoRun --scenario openlibrary_sampled --non-interactive --idle-timeout 30 --duration 600
```

## Ecosystem

- **[TruAgent](https://github.com/truagent-world)** — overall project and organization.
- **[TruLab](https://github.com/truagent-world/TruLab)** — core kernel and CLI that validates and executes scenario packages.
- **[Frontend](https://github.com/truagent-world/Frontend)** — web UI for exploring, running, and inspecting scenarios.
- **[Documentation](https://github.com/truagent-world/Documentation)** — guides, architecture diagrams, and the [Scenario Contract](https://github.com/truagent-world/Documentation/blob/main/reference/scenario-contract.md).
- **Scenarios** (this repository) — runnable `schema_version: "3.0"` scenario packages and the starter template.
