# Virtual Cloud Orchestrator

Local educational simulation of virtual cloud infrastructure. No cloud account, API key or third-party Python package is needed. Requires Python 3.10+.

## Run

```sh
python app.py
```

Open http://127.0.0.1:8000. Do not open HTML directly. Stop with Ctrl+C.

## Features

Configure host count, replica slots, initial deployment size, throughput, failure/recovery probabilities, workload shape, placement policy, seed and budget. Compare fixed and elastic strategies, inspect host placement by tick, review failure events and export CSV or JSON. Experiment history is stored in SQLite and isolated by anonymous session cookie.

## Model

Each tick updates host health, generates demand, adjusts desired replica count when autoscaling is enabled, and places replicas on healthy hosts. Spread balances counts; pack fills hosts first. Requests exceeding modeled capacity are dropped. Costs are arbitrary units per host and running replica per tick, not real cloud prices. Service rate is served/demand, not measured uptime. Budget is advisory; it does not halt deployment. Placement is recomputed each tick without migration delays. Hosts are billed even when failed. No real VMs, networking, storage or Kubernetes resources are provisioned. Pack and spread can yield identical throughput/cost under this simplified homogeneous model.

## Test

```sh
python -m unittest discover -s tests
node --check static/app.js
```

Node is optional for syntax checking only. Generated benchmarks can be regenerated with `python tools/generate_benchmarks.py`. See LOC_REPORT.json for separate physical counts. Generated tests are not unique application features.

## Security and deployment

Loopback-only HTTP server, parameterized SQL, input bounds, origin checks, session isolation, request size limits, CSP and HttpOnly SameSite cookies. This is not a production service; no account authentication, HTTPS, independent penetration testing or full browser rendering verification. Do not expose the server to the internet. Clear browser cookies to start a new anonymous session. Delete the local experiments.sqlite3 file while stopped to reset all history.
