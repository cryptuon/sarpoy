# Troubleshooting

Sarpoy has an API in `sarpoy-api/` and a web interface in `sarpoy-ui/`. Most local problems come from environment settings, a service that is not running, or a stale dependency install.

## Setup fails

- Start from `.env.example` and create your local environment file from it. Never commit real secrets.
- Confirm that the Node version you use matches the project requirements in the README.
- Install dependencies again from a clean state if package downloads were interrupted.
- Keep the first error message, because later errors often follow from it.

## The API does not start

- Check that the port in your environment settings is free.
- Confirm that any database or external service the API needs is running and reachable.
- Recheck connection strings and keys for typing errors, without posting them in an issue.
- Start the API in a terminal so startup errors stay visible.

## The web interface loads but shows no data

- Confirm that the API is running before reloading the interface.
- Check that the interface points at the correct API address for your environment.
- Open the browser developer console and note the first failed request and its status code.
- Try a private browser window to rule out a stale cached page.

## Sign in or permissions fail

- Confirm that you are using the intended account and environment.
- Check whether the account has the role the page requires.
- Sign out, restart both services, and sign in again after changing environment settings.

## Reporting a problem

Open an issue with your operating system, Node version, whether the API or interface failed, steps to reproduce the problem, expected behaviour, actual behaviour, and redacted logs or error text.
