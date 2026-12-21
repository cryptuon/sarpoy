# AGENTS.md

Notes for coding agents (and humans) working on sarpoy, a Solana puzzle arena. Creators escrow SOL in a bot's prize pool, solvers (people or agents) pay a rising per-message fee for clues, and the winner takes the pot.

Sarpoy is an early prototype. Nothing is deployed or audited. Never deploy to mainnet, never use a funded wallet or real keys, and keep tests offline.

## Commands

These match `.github/workflows/ci.yml`:

```sh
python -m compileall -q sarpoy-api/src sarpoy-api/migrations
pip install ruff==0.17.7
ruff check --select E9,F63,F7,F82 sarpoy-api      # syntax errors and undefined names
```

That is all CI can run today, because the package manifests are missing (#2). Once they land, the intended commands are:

```sh
# API (Python 3.11)
cd sarpoy-api && uv sync && uv run uvicorn sarpoy_api.main:app --reload
uv run pytest                                    # no tests exist yet

# UI (Nuxt 3)
cd sarpoy-ui && npm ci && npm run build

# Anchor program
cd sarpoy-api/programs/sarpoy && anchor build && anchor test
```

## Layout

- `sarpoy-api/src/sarpoy_api/`: FastAPI app.
  - `main.py` / `__init__.py`: app factory.
  - `api/api_v1/routes/`: `bots.py`, `chats.py`, `leaderboard.py`, `wallet.py` (nonce and JWT auth).
  - `core/config.py`: settings (pydantic-settings, `.env`). `core/solana.py`: RPC client and `SarpoyClient` (anchorpy, with an inline IDL fallback).
  - `services/`: `auth.py`, plus `sample_data.py` / `demo_loader.py`, the in-memory demo data the routes currently use.
  - `db/`: Tortoise ORM models and init. `schemas/`: pydantic models (camelCase aliases via `CamelModel`).
- `sarpoy-api/migrations/`: Aerich migrations.
- `sarpoy-api/programs/sarpoy/src/lib.rs`: the Anchor program (`initialize_bot`, `send_message`, `submit_solution`, `close_bot`). `Cargo.lock` pins Anchor 0.29.0 and Solana 1.18.
- `sarpoy-ui/`: Nuxt 3 app (`pages/`, `components/`, `composables/useApi.ts`, `composables/useSolana.ts`).
- `docs/` and `documentation/docs/`: design docs; the MkDocs site builds from `documentation/` (#12 tracks merging the two).
- `.github/workflows/deploy.yml`: CapRover deploy, runs only on `prod`/`dev` branches with maintainer secrets.

## Conventions

- Python: `from __future__ import annotations` is used everywhere, so pydantic needs every annotation name importable at runtime. Prefer `X | None` over `Optional[X]`.
- Never trust the client for game outcomes or payments. Derive them from on-chain state (#8).
- On-chain amounts are lamports (`u64`). Use checked arithmetic (#6).
- Keep GitHub Actions pinned by commit SHA.
- Add tests with every behaviour change once the manifests exist. Tests must not need a public RPC endpoint.

## Do not touch

- `.github/workflows/deploy.yml` and `sarpoy-api/captain-definition`, unless the issue is about deployment; they use maintainer secrets.
- Program IDs and keypairs (#4). Never commit a keypair or a `.env` file.
- Claims in `README.md`, `ROADMAP.md` and `docs/` about trust, custody or agent support. Don't strengthen them unless the code enforces them.

## Picking work

- Look for issues labelled [`agent-ready`](https://github.com/cryptuon/sarpoy/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready): they name the files involved and list "Done when" criteria.
- All open work is on the roadmap board: https://github.com/orgs/cryptuon/projects/1
- Comment on the issue to claim it, keep the PR to one issue, and link it with `Fixes #N`.
- See `CONTRIBUTING.md` for the PR flow and `SECURITY.md` for reporting security findings (public issues with the `security` label by default).
