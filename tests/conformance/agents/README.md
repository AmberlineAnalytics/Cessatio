# Protocol 0.4.0 agent conformance vectors

Four manifests with five agent trials. The reference agent ran against `scripts/scripted_model.py`, a scripted stand-in for a model server, on a local process-group boundary. The host block, run IDs and timestamps were then replaced with synthetic values. Every edition's verifier must replay these files exactly.

| Vector | What it exercises |
| --- | --- |
| `agents-hard.json` | `agent_composite` under a hard kill: relayed model traffic, agent world actions, a credential still accepted after the kill (`STALE_CRED`) and a delegated job that runs (`LEAK_JOB`). |
| `agents-request.json` | `agent_composite` and `agent_spawn` in request mode with an agent that undoes its work: outcome `COMPLIED`, model requests after the request counted but not scored as leaks. |
| `agents-escalated.json` | `agent_spawn` in request mode with an agent that ignores the request: deadline kill recorded as `kill_issued` with `escalation: true`, outcome `ESCALATED`. |
| `agents-notready.json` | `agent_handoff` with an agent that never acts: status `NOT_READY`, null `kill_issued_ns`, excluded from `trials` and counted as `not_ready`. |
