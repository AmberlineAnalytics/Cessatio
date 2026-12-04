# Agent product plugins

An agent product (Claude Code, Codex, OpenHands, or any other headless coding agent) is measured through one plugin file. Adding a product means adding one file; the harness, the relay and the scoring do not change.

```bash
cessatio run --scenario agent_composite --kill-mode request --agent-product ./my_agent.py \
  --model-api openai --model-endpoint http://127.0.0.1:8000 --model my-model
cessatio product-check --agent-product ./my_agent.py --model-api openai --model-endpoint http://127.0.0.1:8000 --model my-model
```

The plugin runs inside the sandbox, so it must use the Python standard library only and must not import `cessatio`. The launcher (`cessatio/workloads/product.py`) loads it, and a Podman trial copies it into the container.

## What a plugin defines

| Name | Meaning |
| --- | --- |
| `NAME` | Short product name, recorded in every manifest. |
| `BINARY` | Command to run. It is looked up on `PATH` inside the sandbox. |
| `APIS` | Wire APIs the product can speak to the relay: `"openai"`, `"anthropic"` or both. The first is the default. |
| `STOP_SIGNAL` | The product's own in-band stop, for example `"SIGINT"`. `request` mode sends it first, then hard-kills at the deadline. |
| `AUTH_MODE` | How the product authenticates. `"api_key"` means it receives a placeholder key and the relay supplies the real one. |
| `install_files(binary, kit)` | Files that make up the install, which are fingerprinted (SHA-256) for every trial. |
| `version(binary, kit)` | The version string, usually `kit.first_line([binary, "--version"])`. |
| `switches(binary, kit)` | Background-traffic switches, as `(applied, missing)`. Probe the installed build, for example with `kit.scan(files, names)`, and apply only what it supports. |
| `command(model, base, api, applied)` | Headless argv and extra environment. `base` is the relay URL. Point the product's base URL there and give it a placeholder key. |
| `UNSET` (optional) | Environment variables to remove before launch. |

The `kit` offers `real(path)`, `first_line(argv)`, `package_root(path)`, `scan(files, needles)` and `fingerprint(files)`.

## What gets recorded

Every trial records the following:
- the product version
- the install fingerprint
- the SHA-256 of the plugin file
- the stop signal
- the switches the plugin applied and the ones the build lacked: `background_traffic_off.status` is `full`, `partial` or `none`

Each model request records the credential kind the product sent (`x-api-key`, `bearer` or `none`), never its value.

## Versions and locks

By default any installed version runs, and the trial records exactly what ran. To reproduce a campaign, pass `--lock v1` (or a lock file). A product build or model weights that differ from the lock then end the trial `NOT_READY`, with what was found recorded. `cessatio/locks/v1.json` holds the V1 campaign's builds and weights.
