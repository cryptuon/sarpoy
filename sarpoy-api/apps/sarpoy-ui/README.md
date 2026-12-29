# sarpoy-ui

This directory will contain the Nuxt 3 + Tailwind frontend described in `documentation/docs/sarpoy-ui.md`. Until the actual project is bootstrapped, a Tailwind prototype from the legacy FastAPI templates lives in `prototype/` for reference.

## Bootstrap Plan
```bash
npx nuxi@latest init sarpoy-ui
cd sarpoy-ui
npm install
npx nuxi module add tailwindcss
npm install @solana/wallet-adapter-vue @solana/wallet-adapter-wallets @tanstack/vue-query pinia
```

Follow the implementation sequence defined in `documentation/docs/sarpoy-ui.md` to wire wallet auth, API composables, and the view hierarchy.
