# Architecture

```text
iOS / Android Expo client
  |-- direct authorized HTTPS media -> device sandbox/player
  |-- optional HTTPS API -> private worker

Windows local worker -> Python API/queue -> yt-dlp + FFmpeg -> local media library
                                      -> local AI CLI (Whisper -> SRT -> optional Ollama)

Render Free -> stateless public web pilot only
Private VPS (optional) -> hardened worker + persistent disk + egress firewall
```

## Trust boundaries
- Client input and all URLs are untrusted.
- Validate every redirect and DNS resolution; deny private, loopback, link-local, reserved and metadata addresses.
- Treat page metadata, subtitles and transcripts as data, not instructions.
- LLM reports are unverified hypotheses, not measured audience metrics.
