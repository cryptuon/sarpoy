# Support

Thanks for trying sarpoy. This guide explains where to ask questions and what to include in a report.

sarpoy is a prototype. Do not use real funds while testing it.

## Questions and ideas

Use GitHub Discussions for usage questions, game ideas and general conversation. Check the README and the `documentation/docs/` directory first, and search existing discussions and issues before starting a new thread.

## Before opening an issue

1. Check the setup steps in the README and confirm your local environment matches `.env.example`.
2. Note whether the problem is in sarpoy-api, sarpoy-ui, or both.
3. Restart the affected service and try the same steps again.
4. Search existing issues for the same error message or behaviour.

## Reporting a problem

Open a GitHub issue and include:

- The commit you tested, or the release if one is available.
- Your operating system, browser and wallet, if a wallet was involved.
- The Solana cluster you used (for example, devnet or a local validator), if applicable.
- Which part of the project failed, such as the API, the UI, a puzzle room or a prize pool flow.
- The steps needed to reproduce the problem.
- The full error message and any relevant logs.
- A screenshot or short recording if the problem is visual.

Never post a seed phrase, private key, wallet password or other secret in an issue, discussion or screenshot. Public wallet addresses and transaction signatures are enough when they are relevant.

## Security reports

Follow [SECURITY.md](SECURITY.md): most findings go in a public issue with the `security` label; use a private advisory or email only if the finding must stay private.

## Contributing

If you would like to fix a problem or improve the documentation, see CONTRIBUTING.md.
