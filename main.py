import os
from pyrogram import Client, filters

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_TOKEN = os.environ["BOT_TOKEN"]

app = Client(
    "moscow_music",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text(
        "𓏺 𝗠𝗼𝘀𝗰𝗼𝘄 𝗠𝘂𝘀𝗶𝗰\n\n"
        "Welcome! Music Source is online.\n"
        "Owner: @w_x_t1"
    )

@app.on_message(filters.command("help"))
async def help_command(client, message):
    await message.reply_text(
        "Music Commands:\n"
        "/play - Play music\n"
        "/pause - Pause\n"
        "/resume - Resume\n"
        "/skip - Skip\n"
        "/stop - Stop"
    )

app.run()
