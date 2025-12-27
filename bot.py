from pyrogram import Client, filters

API_ID = 26125815
API_HASH = "cf59945ce6594c96eb8242efcf1e6c2f"
BOT_TOKEN = "8522428744:AAEK-COF0DqbYwv15ZWhluqnGlqJUX-O_GA"

CHANNEL = "@Tgpatshalalive"

app = Client(
    "bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.private & filters.text)
def start(client, message):
    try:
        client.get_chat_member(CHANNEL, message.from_user.id)
    except:
        message.reply("❌ আগে আমাদের চ্যানেলে Join করুন")
        return

    message.reply("✅ Access Granted\nVideo link পাঠান")

app.run()
