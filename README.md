# Telegram Signal Auto-Forwarder

Forwards messages from @NiftyLiveSignals2026Bot to @treding_academy_telugu automatically.

## Setup
1. Get `API_ID` and `API_HASH` from https://my.telegram.org (API development tools).
2. Generate `SESSION_STRING` locally (optional but recommended for Railway restarts):
   `python -c "from telethon.sync import TelegramClient; from telethon.sessions import StringSession; c = TelegramClient(StringSession(), API_ID, API_HASH); c.start(); print(c.session.save())"`
3. Upload these files to a GitHub repository.
4. Deploy on Railway and set environment variables:
   - `API_ID`
   - `API_HASH`
   - `SESSION_STRING` (recommended)
   - `SOURCE_BOT` = `NiftyLiveSignals2026Bot`
   - `TARGET_CHANNEL` = `@treding_academy_telugu`
