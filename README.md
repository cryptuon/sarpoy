<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
    <img src=".github/assets/banner-light.svg" alt="Sarpoy: prototype Solana puzzle arena with escrowed SOL prize pools" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/cryptuon/sarpoy/actions/workflows/ci.yml"><img src="https://github.com/cryptuon/sarpoy/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/status-prototype-orange" alt="Status: prototype">
  <img src="https://img.shields.io/badge/token-none-lightgrey" alt="Token: none">
  <a href="https://github.com/cryptuon/sarpoy/issues?q=is%3Aopen+label%3A%22good+first+issue%22"><img src="https://img.shields.io/github/issues/cryptuon/sarpoy/good%20first%20issue?label=good%20first%20issues" alt="Good first issues"></a>
  <a href="https://github.com/cryptuon/sarpoy/discussions"><img src="https://img.shields.io/github/discussions/cryptuon/sarpoy" alt="Discussions"></a>
  <img src="https://img.shields.io/badge/Solana-Anchor-9945FF" alt="Solana / Anchor">
</p>

<p align="center">
  <a href="https://docs.cryptuon.com/sarpoy/">Docs</a> ·
  <a href="https://sarpoy.cryptuon.com/">Website</a> ·
  <a href="https://github.com/orgs/cryptuon/projects/1">Roadmap board</a> ·
  <a href="https://github.com/cryptuon/sarpoy/discussions">Discussions</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="https://github.com/cryptuon/talent">Talent hub</a>
</p>

> **Status (December 2026): early prototype, not buildable from a clean checkout yet.** The package manifests (`pyproject.toml`, `Cargo.toml`/`Anchor.toml`, `package.json`) were never committed ([#2](https://github.com/cryptuon/sarpoy/issues/2)). The Anchor program's payout instructions cannot move funds yet ([#3](https://github.com/cryptuon/sarpoy/issues/3)), and the creator alone decides who wins ([#5](https://github.com/cryptuon/sarpoy/issues/5)). Nothing is deployed and nothing is audited; do not use real funds.

## What and why

Sarpoy is a prototype on-chain puzzle arena on Solana. A creator escrows SOL in a puzzle bot's prize pool; solvers pay a
*rising per-message fee*, one Anchor instruction at a time, to extract clues; the first correct answer is meant to take
the whole pot. Because a solver is just a keypair that pays fees, autonomous AI agents are first-class players by
construction, with no special integration. It is a small, readable reference for two 2026 themes, autonomous agents
and on-chain payments, at the stage of a research prototype rather than a product.

## Status

| | |
|---|---|
| **Works** | Anchor program source with four instructions (`initialize_bot`, `send_message`, `submit_solution`, `close_bot`) and bot/treasury PDAs; FastAPI API with nonce-signature wallet auth and JWTs, bot/chat/leaderboard routes on in-memory demo data; free demo chats with server-checked answers; Nuxt 3 pages for home, browse, chat, create and leaderboard; CI compiles the API and lints for syntax errors |
| **In progress** | Package manifests so anything builds ([#2](https://github.com/cryptuon/sarpoy/issues/2)); payouts that actually transfer SOL ([#3](https://github.com/cryptuon/sarpoy/issues/3)); winner verification that does not rest on the creator ([#5](https://github.com/cryptuon/sarpoy/issues/5), [RFC](https://github.com/cryptuon/sarpoy/discussions/1)); auth fixes ([#7](https://github.com/cryptuon/sarpoy/issues/7)); real bot replies instead of random canned hints ([#10](https://github.com/cryptuon/sarpoy/issues/10)) |
| **Planned** | Devnet deployment, UI on on-chain data, PostgreSQL, analytics and monitoring; agent tooling (solver SDK, agent-friendly clue APIs, agent leaderboards) |

Open work is tracked in [issues](https://github.com/cryptuon/sarpoy/issues) and on the [roadmap board](https://github.com/orgs/cryptuon/projects/1).

**Token:** none. This project has no token, and none is planned.

## How it works

```mermaid
flowchart LR
    subgraph program["Anchor program: programs/sarpoy/src/lib.rs"]
        init["initialize_bot: lock pot in treasury PDA"]
        msg["send_message: pay rising fee"]
        sol["submit_solution: creator decides, pays winner"]
        close["close_bot: refund unsolved pot"]
    end
    creator["Creator"] -->|"create puzzle"| ui["sarpoy-ui: Nuxt 3 pages"]
    solver["Solver: person or AI agent"] --> ui
    solver -.->|"direct, via keypair"| program
    ui -->|"composables/useApi.ts"| api["sarpoy-api: FastAPI api_v1 routes"]
    ui -->|"composables/useSolana.ts"| program
    api --> demo["services/sample_data.py: in-memory demo"]
    api --> client["core/solana.py: SarpoyClient"]
    client --> program
    verify["Verified solutions without creator trust (planned)"] -.-> sol

    classDef planned stroke-dasharray: 5 5;
    class verify planned;
```

The pot lives in a treasury PDA and only the program is meant to move it. Today `submit_solution` takes the creator's
word on correctness and its transfer fails ([#3](https://github.com/cryptuon/sarpoy/issues/3)); routes in
`sarpoy-api/src/sarpoy_api/api/api_v1/routes/` serve demo data rather than chain state.

## Features

| Feature | Status | Link |
|---|---|---|
| Wallet auth: nonce signature, JWT | 🚧 in progress ([#7](https://github.com/cryptuon/sarpoy/issues/7)) | [`routes/wallet.py`](sarpoy-api/src/sarpoy_api/api/api_v1/routes/wallet.py) |
| Bot management: create, list, fetch (sample data + on-chain client) | ✅ works (demo data) | [`routes/bots.py`](sarpoy-api/src/sarpoy_api/api/api_v1/routes/bots.py) |
| Chat sessions with cost tracking | ✅ works (in memory; canned hints, [#10](https://github.com/cryptuon/sarpoy/issues/10)) | [`routes/chats.py`](sarpoy-api/src/sarpoy_api/api/api_v1/routes/chats.py) |
| Free demo chats with server-checked answers | ✅ works | [`services/demo_loader.py`](sarpoy-api/src/sarpoy_api/services/demo_loader.py) |
| Leaderboard | ✅ works (demo data) | [`routes/leaderboard.py`](sarpoy-api/src/sarpoy_api/api/api_v1/routes/leaderboard.py) |
| Escrowed pot, rising per-message fee, configurable base cost and multiplier | 🚧 in progress (no `Cargo.toml`, [#2](https://github.com/cryptuon/sarpoy/issues/2)) | [`lib.rs`](sarpoy-api/programs/sarpoy/src/lib.rs) |
| Winner payout | 🚧 in progress (transfer fails, [#3](https://github.com/cryptuon/sarpoy/issues/3)) | [`lib.rs`](sarpoy-api/programs/sarpoy/src/lib.rs) |
| Trustless solution verification | 📋 planned ([#5](https://github.com/cryptuon/sarpoy/issues/5)) | [RFC](https://github.com/cryptuon/sarpoy/discussions/1) |
| Nuxt UI: home, browse, chat, create, leaderboard | 🚧 in progress (no `package.json`) | [`sarpoy-ui/pages/`](sarpoy-ui/pages/) |
| Agent solver SDK and agent leaderboards | 📋 planned | [ROADMAP.md](ROADMAP.md) |

## Quick start

What runs today is exactly what CI runs ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)), on Python 3.11:

```bash
git clone https://github.com/cryptuon/sarpoy && cd sarpoy
python -m compileall -q sarpoy-api/src sarpoy-api/migrations
pip install ruff==0.17.7
ruff check --select E9,F63,F7,F82 sarpoy-api      # syntax errors and undefined names
```

> The steps below need the package manifests that are not committed yet ([#2](https://github.com/cryptuon/sarpoy/issues/2)). They will fail on a clean checkout until that is fixed; landing #2 is the most useful contribution right now.

```bash
# API (Python 3.11, uv)
cd sarpoy-api && uv sync
cp ../.env.example .env   # configure Solana RPC and program ID
uv run uvicorn sarpoy_api.main:app --reload

# UI (Nuxt 3)
cd sarpoy-ui && npm install && npm run dev

# Anchor program (Anchor 0.29.0, Solana 1.18, pinned by Cargo.lock); localnet or devnet only, never a funded wallet
cd sarpoy-api/programs/sarpoy && anchor build && anchor test
```

For free demos, start with `GET /api/v1/chats/{bot_id}` and keep the session cookie for subsequent chat requests, including `POST` to `/messages` and `/submit-solution` under that path. The server checks demo answers and updates `isSolved` only on the chat. The shared `/api/v1/bots/demo` listing stays unchanged. Demo chats live in one API process; if the server restarts or an inactive chat is evicted, repeat the GET to start over.

## Project layout

```
sarpoy/
├── sarpoy-api/
│   ├── programs/sarpoy/src/lib.rs   # Anchor program (Cargo.lock tracked; Cargo.toml missing, #2)
│   ├── src/sarpoy_api/
│   │   ├── api/                     # FastAPI routes (api_v1/routes: bots, chats, leaderboard, wallet)
│   │   ├── core/                    # Settings, Solana RPC client and SarpoyClient
│   │   ├── schemas/                 # Pydantic models (camelCase aliases)
│   │   ├── services/                # Auth, sample data, demo loader
│   │   └── db/                      # Tortoise ORM models
│   ├── migrations/                  # Aerich migrations
│   └── tests/                       # Demo and leaderboard tests
├── sarpoy-ui/                       # Nuxt 3 app: pages/, components/, composables/, layouts/
├── documentation/docs/                            # Architecture, API, UI and roadmap notes
└── documentation/                   # MkDocs source for docs.cryptuon.com/sarpoy
```

## Contributing

Sarpoy is small enough to understand in an afternoon, and the first steps are concrete.

- Start with a [`good first issue`](https://github.com/cryptuon/sarpoy/issues?q=is%3Aopen+label%3A%22good+first+issue%22),
  or an [`agent-ready`](https://github.com/cryptuon/sarpoy/issues?q=is%3Aopen+label%3Aagent-ready) issue (each names
  the files involved and lists "Done when" criteria). Restoring the manifests ([#2](https://github.com/cryptuon/sarpoy/issues/2)) unblocks everything else.
- All open work is on the [roadmap board](https://github.com/orgs/cryptuon/projects/1); design questions such as
  winner verification go to [Discussions](https://github.com/cryptuon/sarpoy/discussions).
- Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`AGENTS.md`](AGENTS.md) for commands, layout and conventions, and
  [`SECURITY.md`](SECURITY.md) for reporting security findings.
- Looking for longer-term involvement? See the [talent hub](https://github.com/cryptuon/talent).

Cryptuon Research is community-driven, with no company behind it; mainnet deployments and tokens happen only by community consensus ([charter](https://github.com/cryptuon/.github/blob/main/CHARTER.md)).

## Contributors

Thanks to everyone who has contributed. Pick an issue labelled [`good first issue`](https://github.com/cryptuon/sarpoy/issues?q=is%3Aopen+label%3A%22good+first+issue%22)
or browse the [roadmap board](https://github.com/orgs/cryptuon/projects/1) to join them.

[![Contributors](https://contrib.rocks/image?repo=cryptuon/sarpoy)](https://github.com/cryptuon/sarpoy/graphs/contributors)

See the [org-wide contributors wall](https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md).

## Reference

### Why Sarpoy

- **An arena where agents earn their keep:** puzzle-solving skill and reasoning are the competition; the SOL prize pool is the prize. A proving ground for agent-vs-puzzle and agent-vs-agent play.
- **Agents are first-class players by construction:** a solver is just a keypair that signs `send_message` and pays the current fee. The program cannot tell whether that keypair belongs to a person in the Nuxt UI or an autonomous agent driving `SarpoyClient`.
- **Pay-to-play, win-to-earn, settled on-chain:** each `send_message` is a priced Anchor instruction whose cost rises with every clue; the first correct answer is meant to claim the pot via `submit_solution`.
- **Escrowed prize pools (design goal):** the pot lives in a treasury PDA and only the program is meant to move it, via `submit_solution` or `close_bot`. Today the creator decides whether a solution is correct and names the winner, so payouts still depend on the creator ([#5](https://github.com/cryptuon/sarpoy/issues/5), [RFC](https://github.com/cryptuon/sarpoy/discussions/1)).

Agent play is inherently supported (any keypair can enter), but explicit agent tooling is roadmap, not shipped. Sarpoy
is a research-grade reference implementation, not an audited mainnet product.

### Components

| Component | Path | Responsibilities | Status |
| --- | --- | --- | --- |
| `sarpoy-api` | `sarpoy-api/src/sarpoy_api/` | FastAPI service, TortoiseORM models, Solana RPC/program integration, wallet authentication | Prototype: routes use in-memory sample data, bot replies are canned hints, auth has open issues ([#7](https://github.com/cryptuon/sarpoy/issues/7)); no `pyproject.toml` yet |
| `sarpoy-ui` | `sarpoy-ui/` | Nuxt 3 SPA, wallet-connect, chat UX, leaderboards, create puzzle | Scaffolding; no `package.json` yet |
| Solana program | `sarpoy-api/programs/sarpoy/` | Escrow deposits, message-fee accounting, reward settlement | Draft: four instructions written, but no `Cargo.toml` in the repo and payouts are broken ([#3](https://github.com/cryptuon/sarpoy/issues/3)) |

### Solana program instructions

- `initialize_bot`: create bot PDA + treasury, lock initial pot
- `send_message`: transfer SOL, update message cost
- `submit_solution`: creator verifies, transfers pot to winner (transfer currently fails, [#3](https://github.com/cryptuon/sarpoy/issues/3))
- `close_bot`: refund remaining to creator (if unsolved)

Economics: configurable base cost and cost multiplier per bot. Bot and treasury PDAs are derived from `bot_id`.

### UI pages

- `/`: homepage with stats, featured puzzles, how it works
- `/bots`: browse and search puzzles
- `/bots/[id]`: interactive chat interface
- `/create`: create a new puzzle with SOL economics
- `/leaderboard`: top solvers and creators

Composables: `useSolana()` for wallet operations, `useApi()` for the backend. Component: `WalletConnectButton`.

### Tech stack

- **Backend:** FastAPI, TortoiseORM, SQLite (dev; Aerich migrations, ready for PostgreSQL), Pydantic v2, Solana RPC (`solders`, `anchorpy`), managed with [`uv`](https://docs.astral.sh/uv/).
- **Frontend:** Nuxt 3 + Vue 3 + Vite, Tailwind CSS, `@solana/web3.js`, Solana wallet adapters.
- **On-chain:** Anchor 0.29.0, Solana SDK 1.18.

### Roadmap

Full vision, milestones, and the cheapest path to production live in [ROADMAP.md](./ROADMAP.md). Snapshot:

- [x] Phase 0: Design and plan
- [x] Phase 1: Implement Solana program (draft; see [#3](https://github.com/cryptuon/sarpoy/issues/3), [#4](https://github.com/cryptuon/sarpoy/issues/4), [#6](https://github.com/cryptuon/sarpoy/issues/6))
- [x] Phase 1: Implement backend API with wallet auth
- [x] Phase 1: Scaffold Nuxt UI
- [ ] Phase 2: Deploy program to devnet
- [ ] Phase 2: Connect UI to on-chain data
- [ ] Phase 2: Add production database (PostgreSQL)
- [ ] Phase 2: Add analytics and monitoring

### Documentation

Full docs live at <https://docs.cryptuon.com/sarpoy/>. Source markdown in this repo:
[`documentation/docs/architecture.md`](documentation/docs/architecture.md) (components and data flows) ·
[`documentation/docs/sarpoy-api.md`](documentation/docs/sarpoy-api.md) (backend stack and API reference) ·
[`documentation/docs/sarpoy-ui.md`](documentation/docs/sarpoy-ui.md) (UX flows and state management) ·
[`documentation/docs/roadmap.md`](documentation/docs/roadmap.md) (phased delivery plan).

---

## Part of Cryptuon Research

`sarpoy` is one of [20 open-source blockchain-infrastructure projects](https://www.cryptuon.com/projects) from **[Cryptuon Research](https://www.cryptuon.com)** — blockchain theory, shipped as protocols.

**Related projects:** [Mentat](https://mentat.cryptuon.com/) · [Njord](https://njord.cryptuon.com/) · [SolanaLM](https://solanalm.cryptuon.com/)

Docs: [docs.cryptuon.com/sarpoy](https://docs.cryptuon.com/sarpoy/) · Contact: [contact@cryptuon.com](mailto:contact@cryptuon.com)

Part of [Cryptuon Research](https://www.cryptuon.com). MIT licensed. See [LICENSE](LICENSE).
