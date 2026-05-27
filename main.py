from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env", override=True)

import discord
import asyncio
import os
from multiprocessing import Process

AUDIO_FILE = "asde.mp3"


def run_bot(token: str, voice_channel_id: int):

    intents = discord.Intents.default()
    intents.voice_states = True

    client = discord.Client(intents=intents)
    voice_client = None

    def get_audio():
        return discord.FFmpegPCMAudio(AUDIO_FILE, executable="ffmpeg", options="-vn")

    def play_audio(vc):
        if vc.is_playing():
            return
        vc.play(get_audio())

    async def safe_connect():
        nonlocal voice_client

        channel = client.get_channel(voice_channel_id)

        if not isinstance(channel, discord.VoiceChannel):
            print("Voice channel not found")
            return None

        try:
            voice_client = await channel.connect(reconnect=False)
            print(f"Connected: {channel.name}")
            return voice_client

        except Exception as e:
            print(f"Connect failed: {e}")
            return None

    @client.event
    async def on_ready():
        print(f"Logged in as {client.user}")

        vc = await safe_connect()
        if vc:
            play_audio(vc)

    @client.event
    async def on_voice_state_update(member, before, after):
        nonlocal voice_client

        if member.id != client.user.id:
            return

        if after.channel is None:
            await asyncio.sleep(5)
            vc = await safe_connect()
            if vc:
                play_audio(vc)

    client.run(token)


# -----------------------------
# MULTI BOT CONFIG
# -----------------------------

if __name__ == "__main__":
    print("BOT1:", os.getenv("BOT1_TOKEN"))

    bots = [
        {"token": os.getenv("BOT1_TOKEN"), "voice_channel": 1505580214694973480},
        {"token": os.getenv("BOT2_TOKEN"), "voice_channel": 1505580060613017630},
        {"token": os.getenv("BOT3_TOKEN"), "voice_channel": 1505580143098466465},
        {"token": os.getenv("BOT4_TOKEN"), "voice_channel": 1505566869636124796},
        {"token": os.getenv("BOT5_TOKEN"), "voice_channel": 1506423230099886181},
        {"token": os.getenv("BOT6_TOKEN"), "voice_channel": 1506423108490231818},
        {"token": os.getenv("BOT7_TOKEN"), "voice_channel": 1506423343773909042},
        {"token": os.getenv("BOT8_TOKEN"), "voice_channel": 1505676675222994964},
        {"token": os.getenv("BOT9_TOKEN"), "voice_channel": 1505951115748053012},
        {"token": os.getenv("BOT10_TOKEN"), "voice_channel": 1505566869636124795},
    ]

    processes = []

    for bot in bots:
        if not bot["token"]:
            print("Missing token, skipping bot")
            continue

        p = Process(
            target=run_bot,
            args=(bot["token"], bot["voice_channel"])
        )

        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    processes = []

    for bot in bots:
        if not bot["token"]:
            print("Missing token, skipping bot")
            continue

        p = Process(
            target=run_bot,
            args=(bot["token"], bot["voice_channel"])
        )

        p.start()
        processes.append(p)

    for p in processes:
        p.join()
