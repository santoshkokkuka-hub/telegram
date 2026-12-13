import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
SESSION_STRING = os.environ.get("SESSION_STRING", "").strip()

SOURCE_BOT = os.environ.get("SOURCE_BOT", "NiftyLiveSignals2026Bot").lstrip("@")
TARGET_CHANNEL = os.environ.get("TARGET_CHANNEL", "@treding_academy_telugu")

session = StringSession(SESSION_STRING) if SESSION_STRING else "signal_session"
client = TelegramClient(session, API_ID, API_HASH)


@client.on(events.NewMessage(from_users=SOURCE_BOT))
async def forward_signal(event):
    message_text = event.raw_text or ""
    if message_text.strip():
        await client.send_message(TARGET_CHANNEL, message_text)
        print("Signal forwarded to channel!")


async def main():
    await client.start()
    print("Auto-Forwarder is active and listening...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    client.loop.run_until_complete(main())
