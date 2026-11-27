# Universal Downloader — Codex workspace

Этот репозиторий содержит лёгкий публичный web pilot в корневом `app.py` и план переноса полной разработки в VS Code + Codex. Полный исходный handoff-пакет включён в архив `UniversalDownloader_Codex_Handoff.zip` (скачать из текущего чата и распаковать локально).

## Важно
- Render Free здесь обслуживает только лёгкую stateless-страницу. Это не полноценный downloader backend и не постоянное хранилище видео.
- Полный прототип находится в handoff-пакете: `mobile/`, `server/`, `ai/`, `cloud/`.
- DramaWave share URL — страница эпизода; работающего экстрактора нет. Не обходить DRM/paywall.
- Репозиторий сейчас публичный. Не добавляйте `.env`, токены, пароли, личные данные и видео.
- Не изменяйте сервис `messenger-x`.

## Передача Codex
Читайте `AGENTS.md`, затем `CODEX_PLAN.md` и `CODEX_FIRST_TASK.md`. Реальные тесты/сборки должны быть подтверждены отдельно; не считать макеты и старые отчёты доказательством готовности.

Состояние на 2026-11-27: Render service `universal-downloader` создан на Free во Frankfurt; публичный URL: https://universal-downloader-is82.onrender.com. Полный backend не развёрнут.