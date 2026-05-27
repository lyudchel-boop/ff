import asyncio
from telethon import TelegramClient
from telethon.tl.functions.account import UpdateEmojiStatusRequest
from telethon.tl.types import EmojiStatus

# Твои данные с my.telegram.org
api_id = 12345678
api_hash = "YOUR_API_HASH"

# Эмодзи ID (НЕ обычные emoji)
# Это кастомные Telegram emoji document_id
EMOJIS = [
    5210952531676504517,  # ❤️
    5210952531676504518,  # 🧡
    5210952531676504519,  # 💛
    5210952531676504520,  # 💚
    5210952531676504521,  # 💙
    5210952531676504522,  # 💜
]

client = TelegramClient("session", api_id, api_hash)

async def main():
    await client.start()

    i = 0

    while True:
        emoji_id = EMOJIS[i % len(EMOJIS)]

        await client(
            UpdateEmojiStatusRequest(
                emoji_status=EmojiStatus(
                    document_id=emoji_id
                )
            )
        )

        print(f"Changed to {emoji_id}")

        i += 1

        await asyncio.sleep(5)

with client:
    client.loop.run_until_complete(main())
