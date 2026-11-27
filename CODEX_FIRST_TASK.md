# First Codex task

You are taking over an existing prototype, not starting from scratch.

1. Read `AGENTS.md`, `CODEX_PLAN.md`, `README.md`, and `docs/STATUS.md`.
2. Inspect source tree, git status and current root `app.py`. Render auto-deploys root `app.py`; do not break the public pilot or touch `messenger-x`.
3. Run all documented Python and Node tests. Record actual output.
4. Inspect Expo SDK 55 dependency setup. Run `npm install`, `npm run setup:media`, `npx expo install --fix`, `npx expo-doctor`, `npm test`. Fix reproducibility issues only.
5. Audit `server/app.py`, `server/series.py`, `cloud/` for SSRF, DNS rebinding, redirects, file path traversal, symlinks, auth, rate limiting, quotas, subprocess safety and log leakage.
6. Create `docs/BASELINE_AUDIT.md` with architecture, test output, security findings, prioritized blockers, changed files and tests unavailable without real devices/accounts.
7. Stop and present findings before implementing the next milestone.

Do not implement a DramaWave extractor, bypass DRM/paywalls, deploy the full worker to Render Free, or claim native builds are installed.