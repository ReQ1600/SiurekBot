import discord
from dotenv import load_dotenv
import os

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

siurek = discord.Bot(intents=intents)

@siurek.event
async def on_ready():
    print(f"{siurek.user} ready")

@siurek.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if message.content.startswith("!"):
        if message.content == "!ping":
            await message.channel.send("Pong!")

with open("key", "r") as f:
    TOKEN = f.readline().strip()

siurek.run(TOKEN)