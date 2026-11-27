# Roadmap — Universal Downloader

## Product target
Hybrid product: (1) on-device direct HTTPS media downloads for authorized direct files; (2) private Windows worker for supported public sources and FFmpeg; (3) optional hardened VPS worker. Separate local AI CLI analyses transcripts and produces subtitle/dramaturgy hypotheses.

## Baseline v1.0 RC1
- Mobile: Expo SDK 55, direct HTTPS media path, server connection, local media library/player. Not yet proven on physical iPhone/Android; no signed IPA/APK.
- Server: Python API, yt-dlp queue, series candidate discovery, library and merge CLI. Prototype; not safe for public exposure.
- AI: Faster-Whisper + optional Ollama CLI; transcript-only analysis; not connected to app.
- Cloud: Docker/Caddy VPS example only; no real VPS deployment.
- Render: only lightweight root `app.py` pilot, Free tier. Not the downloader worker; no persistent media storage.
- DramaWave: share-link pattern detection only. No working extractor or verified media endpoint.

## Milestone 0 — reproducible workspace
- Unpack `UniversalDownloader_Codex_Handoff.zip` into local working copy.
- Run server tests: `cd server; py -m unittest test_series test_library -v`.
- Run AI tests: `cd ai; py -m unittest test_analyze -v`.
- Run mobile: `cd mobile; npm install; npm run setup:media; npx expo install --fix; npx expo-doctor; npm test`.
- Fix clean-install scripts/dependency declarations; add CI.

## Milestone 1 — security blocker
- Audit URL validation, redirects, DNS rebinding, private/reserved IPv4/IPv6, metadata endpoints, subprocess timeouts, output limits, path traversal, symlinks, authentication, rate limits, file quotas and log redaction.
- Add redirect-by-redirect validation and enforce outbound network policy at firewall/container layer.
- Do not publish backend until independent security checks pass.

## Milestone 2 — Windows worker
- Reproducible venv/setup, pinned dependencies, SQLite job state, persistent queue, cancellation/retry, disk quotas and cleanup.
- Test with user-owned small MP4 and explicitly permitted sources.

## Milestone 3 — iOS/Android
- Resolve Expo SDK 55 package compatibility; use secure credential storage; test file download, cancellation, resume, low-storage handling and offline playback on real devices.
- Build via EAS/TestFlight and Android APK/AAB; record build IDs. No build artifact currently exists.

## Milestone 4 — platform adapters
- Implement only documented/authorized public APIs or direct media URLs. Maintain capability states: direct media, metadata-only, playlist, unsupported/protected.
- DramaWave share page must remain unsupported unless a permitted public endpoint is documented and tested. Never bypass DRM/paywall/login.

## Milestone 5 — optional cloud
- Keep Render Free as stateless UI/demo only. A real worker needs a private VPS with persistent storage, egress firewall, quotas, TLS, backups, monitoring and confirmed budget.

## Milestone 6 — AI
- Reproducible transcription, SRT, optional translation and structured JSON. Add visual sampling separately and label source evidence. Add human annotation/evaluation. Never infer real retention from transcript.

## Milestone 7 — release
- Security review, CI, locked dependencies, privacy notice, backups, real-device tests, signed iOS/Android builds, end-to-end test and release notes.

First action: follow `CODEX_FIRST_TASK.md`; audit before feature expansion.