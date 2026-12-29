# SYNTHESIS

SYNTHESIS is a local-first, privacy-preserving, trace-native agent orchestration
prototype. It combines a code graph, a bounded RARV loop, policy/approval
checks, local model adapters, and an auditable JSONL ledger.

## Status

Phase 2 and Phase 3 implementation is present under `synthesis/src/synthesis`.
The main working path is the **golden demo** exercised by the test suite: index a
small Python repository, find a symbol, propagate the change impact, run a
bounded fix loop, apply an exact-line patch, re-run pytest, and verify the
ledger hash chain.

The API, worker, and dashboard apps are placeholders (package stubs only). The
Dockerfiles and compose file describe the intended local stack but are not a
running product yet.

## Layout

- `synthesis/src/synthesis/packages/codegraph` — Python AST parser, graph store,
  change propagation, and single-line patch writer.
- `synthesis/src/synthesis/packages/loop_engine` — RARV loop, model output
  validator, gates, termination, and hashing.
- `synthesis/src/synthesis/packages/modelpool` — local adapters for Ollama,
  LM Studio, Jan, and MLX, plus discovery and timeouts.
- `synthesis/src/synthesis/packages/observability` — ledger, spans, redaction,
  trace completeness, and benchmarks.
- `synthesis/src/synthesis/packages/sandbox` — argv-only command runner,
  workspace path confinement, and TOCTOU-safe path checks.
- `synthesis/src/synthesis/packages/{router,policy,approvals,memory,world_model}`
  — routing, policy constants, approvals, memory hashing, and world-model data.
- `synthesis/src/synthesis/apps/cli` — Typer CLI (`synthesis doctor|run|ledger|dashboard|benchmark`).
- `tests/` — unit, integration, and security tests (215 tests, 20 live-backend
  tests skip when Ollama/Langfuse are not available).
- `home/user/` — phase exit checklists; `uploads/` — architecture document.

## Setup and checks

```bash
cd synthesis
uv sync --extra dev
uv run ruff check src ../tests
uv run pytest -q ../tests
```

Without `uv`:

```bash
python -m pip install -e "./synthesis[dev]"
ruff check synthesis/src tests
pytest -q
```

Tests run locally against the golden demo fixture and skip tests that require a
live local model backend. The `ollama` adapter defaults to
`http://localhost:11434`.

## Security notes

- The sandbox runs commands with `subprocess.run(shell=False)` and an argv
  allowlist/denylist. Shell strings are rejected; arguments that look like paths
  must resolve inside the workspace. Note that allowlisted interpreters such as
  `python -c` can still execute code, so only run trusted tasks in the sandbox.
- Path resolution checks each path component for symlinks and confines paths to
  the workspace.
- The ledger redacts secret-like keys and values before persistence and checks
  that no secret patterns remain.
- The compose file binds PostgreSQL and Langfuse to `127.0.0.1` and requires
  `NEXTAUTH_SECRET` and `LANGFUSE_SALT` to be set in the environment. It is a
  local development stack, not a production deployment.
- Do not commit `.env`, API keys, or generated ledgers.

## Known limitations

- Only the golden demo flow is implemented end to end. The API, worker, and
  dashboard containers are stubs.
- Live Ollama/LM Studio/Jan/MLX calls, Langfuse tracing, and Docker Compose were
  not run in this review.
- The benchmark JSON files record earlier runs and were not regenerated.
