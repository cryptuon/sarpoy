# Troubleshooting

A clean checkout does not build yet. The package manifests were never committed, which is tracked in #2, so a fresh install will fail until that lands. The checks below cover the real settings in the code today, for when you have a working tree.

Sarpoy has an API in `sarpoy-api/` and a web interface in `sarpoy-ui/`. Most local problems come from environment settings, a service that is not running, or a stale dependency install.

## Setup fails

- Start from `.env.example` and create your local environment file from it. Never commit real secrets.
- Confirm Python 3.11 for the API, which is the version the README checks for. The README gives no required Node version, so a Node version mismatch is not the thing to chase.
- The settings the code reads are `DATABASE_URL`, `JWT_SECRET` and `SOLANA_RPC_URL` for the API, and `API_BASE_URL` for the UI. If a value is not in `.env.example`, the code does not read it.
- Keep the first error message, because later errors often follow from it.

## The API does not start

- There is no port setting in `core/config.py`, so do not look for one in your environment file.
- Leave `DATABASE_URL` unset to use the local SQLite database. If you set it, confirm that database is running and reachable.
- Set a strong `JWT_SECRET` before deployment. Leaving it commented out uses a development fallback locally.
- Check that `SOLANA_RPC_URL` points at a reachable endpoint. The default is devnet.
- Start the API in a terminal so startup errors stay visible.

## The web interface loads but shows no data

- Confirm that the API is running before reloading the interface.
- Check `API_BASE_URL`, which is where the UI looks for the API. The default is `http://localhost:8000`.
- Open the browser developer console and note the first failed request and its status code.
- Try a private browser window to rule out a stale cached page.

## Sign in fails

- Auth is a wallet nonce signature plus a JWT. There are no account roles, so a missing role is never the cause.
- Confirm the connected wallet is the one you meant to use, and sign the nonce again if the first attempt was rejected or timed out.
- If `JWT_SECRET` changed since you signed in, old tokens will not verify. Sign in again.
- Check that your wallet cluster matches `SOLANA_RPC_URL`, for example devnet in both.

## Reporting a problem

Open an issue with your operating system, your Python version, whether the API or the interface failed, steps to reproduce the problem, expected behaviour, actual behaviour, and redacted logs or error text. Never post a real `JWT_SECRET`, a seed phrase or a private key.
