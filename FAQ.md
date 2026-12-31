# Frequently asked questions

## What is Sarpoy?

Sarpoy is a prototype Solana puzzle arena. A creator escrows SOL in a puzzle bot prize pool, players pay a rising per-message fee for clues, and the first correct answer is meant to take the pot.

## Is it safe to use with real funds?

No. The [README](README.md) is clear that Sarpoy is an early prototype, nothing is deployed, nothing is audited, and real funds should not be used.

## Does Sarpoy have a token?

No. The project has no token, and none is planned.

## Why does a clean checkout not build yet?

The package manifests were never committed, so the API, UI and Anchor program cannot all be built from a clean checkout yet. The README links the tracking issue, and restoring the manifests is described as the most useful contribution.

## How does a puzzle work?

The design uses four Anchor instructions: `initialize_bot` creates the bot and treasury, `send_message` pays the current clue fee, `submit_solution` is meant to pay the winner, and `close_bot` refunds the creator if the puzzle is unsolved. Payouts and trustless winner verification are still in progress, so read the status table in the README before relying on any of this.

## Where is the documentation?

Start with the README, then the guides in the `documentation/docs/` directory for architecture, the API and the UI. [ROADMAP.md](ROADMAP.md) covers the phased delivery plan.

## How do I contribute?

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md), then look for a good first issue. Design questions belong in Discussions, and security findings should follow [SECURITY.md](SECURITY.md).
