# Codex instructions — Universal Downloader

## Mission
Maintain a secure personal media utility for Windows, iOS, Android and optional cloud. Download only media the user is authorized to save. The supplied DramaWave share URL is a webpage, not a verified media URL.

## Mandatory rules
1. Inspect source and git diff before edits. Plan briefly, make small changes, run relevant tests, report exact results.
2. Never claim feature/device/build/deployment success without evidence. Distinguish code implemented, unit-tested, integration-tested and device-tested.
3. Never bypass DRM, paywalls, login, subscription gates or platform access controls. Do not steal cookies/session tokens.
4. Treat URLs as hostile. Before any server-side fetch, defend against SSRF and DNS rebinding: reject loopback/private/link-local/reserved/metadata IPs, validate DNS answers and every redirect hop, restrict ports, and enforce network egress firewall. Do not expose current server publicly before security review.
5. Do not deploy the downloader worker or media storage on Render Free. Render Free is only for lightweight stateless demo/UI. No persistent media storage assumption.
6. Keep existing `messenger-x` service untouched. Root `app.py` is the small Render pilot; commits to main trigger auto-deploy.
7. This GitHub repository is public. Never commit secrets, `.env`, tokens, private media, user data or signed URLs. Only `.env.example` placeholders.
8. AI analysis is unverified. Transcript analysis is not visual scene analysis and does not measure audience retention.

## Architecture
- `mobile/`: Expo SDK 55 client; direct mode accepts only direct HTTPS media URLs; local files/player.
- `server/`: private/local Python API, yt-dlp queue, series discovery and media library. Prototype, not public-safe.
- `ai/`: local Faster-Whisper + optional Ollama CLI; transcript-first.
- `cloud/`: private VPS Docker/Caddy reference; requires persistent disk, egress isolation, quotas, TLS, backups and monitoring.
- root `app.py`: lightweight stateless Render pilot only.

## Workflow
1. Read README, CODEX_PLAN and CODEX_FIRST_TASK.
2. Run Python tests in `server/`, AI tests in `ai/`, Node tests in `mobile/`.
3. Run Expo dependency reconciliation and `npx expo-doctor` before mobile changes.
4. Add tests for error paths/security boundaries.
5. Update `docs/STATUS.md` and roadmap after changes.
6. Do not claim a DramaWave adapter, IPA/APK install or production cloud backend unless tested.

## Done means
Implementation + automated tests + docs + error-path tests + required real-device verification. Clearly list any missing device/cloud tests.