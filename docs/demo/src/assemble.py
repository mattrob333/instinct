#!/usr/bin/env python3
"""Assemble docs/demo/instinct-demo.html from the source layers.
Run from docs/demo/src/:  python3 assemble.py
Layers (order matters): shell-head (CSS) -> shell-app (runtime + DATA + state)
-> shell-v2 (journey v2, per-unit content, TABS registry) -> kept run-1 agent
modules -> v2 agent modules (intake, reveal) -> Signet payload -> shell-v3
(hand-built session tabs + Agent Builder embed) -> shell-v4 (BIC cards, systems
tab, Company Model deliverable) -> shell-v5 (Priorities ToC simulation)
-> shell-v6 (advisor-portfolio Home) -> shell-v7 (agent detail pages + the
EU-AI-Act-shaped Agent Audit Register; owns the Agents screen) -> shell-v8
(the closer: reveal order form, research-brief hierarchy, weekly-review
ritual) -> shell-v9 (the Pulse: workspace front door per ADR-0015 —
living-system reel, Sources drawer, governed-ticket detail; splices "pulse"
into JOURNEY before "model") -> shell-v10 (EXPERIMENTAL, this branch only:
the Framework Bench, Fig. 01·B embedded via BENCH_B64 iframe as an
engagement stop; splices "bench" into JOURNEY after "intake").
Later registerScreen/registerTab calls override earlier ones by id.
"""
import json, base64
run1 = json.load(open("modules.json")); v2 = json.load(open("modules-v2.json"))
signet = open("../signet-dark.html").read()
b64 = base64.b64encode(signet.encode()).decode()
bench_b64 = base64.b64encode(open("../../explainers/framework-bench.html").read().encode()).decode()
parts = [open("shell-head.html").read(), open("shell-app.html").read(), open("shell-v2.html").read()]
for k in ['research','model','systems','priorities,agents','governance,evidence','review,home']: parts.append(run1[k])
for k in ['intake','reveal']: parts.append(v2[k])
parts.append("<script>window.SIGNET_B64=" + json.dumps(b64) + ";</script>")
parts.append("<script>window.BENCH_B64=" + json.dumps(bench_b64) + ";</script>")
for f in ['shell-v3.html','shell-v4.html','shell-v5.html','shell-v6.html','shell-v7.html','shell-v8.html','shell-v9.html','shell-v10.html']: parts.append(open(f).read())
open("../instinct-demo.html","w").write("\n".join(parts))
print("assembled ../instinct-demo.html")
