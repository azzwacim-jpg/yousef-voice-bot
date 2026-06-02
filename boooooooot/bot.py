import discord


import os
TOKEN = os.getenv("TOKEN")
VOICE_CHANNEL_ID = 1511298095399436328

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot connected as {client.user}")

    voice_channel = client.get_channel(VOICE_CHANNEL_ID)

    if voice_channel:
        await voice_channel.connect()
        print("Connected to voice channel")
    else:
        print("Voice channel not found")

client.run(TOKEN)