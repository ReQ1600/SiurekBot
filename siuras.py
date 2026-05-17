import discord
from discord.ext import commands
import yt_dlp
import random

YTDL_OPTIONS = {
    "format": "bestaudio/best",
    "noplaylist": True,
    "quiet": True,
}

FFMPEG_OPTIONS = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn"
}

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

song_queues = {}

def get_queue(guild_id: int):
    if guild_id not in song_queues:
        song_queues[guild_id] = []
    return song_queues[guild_id]

async def play_next(ctx):
    vc = ctx.guild.voice_client
    queue = get_queue(ctx.guild.id)

    if not queue:
        return

    song = queue.pop(0)

    source = discord.FFmpegPCMAudio(song["url"])

    def after_playing(error):
        if error:
            print(error)

        siuras.loop.create_task(play_next(ctx))

    vc.play(source, after=after_playing)

    await ctx.send(f"gram: {song['title']}")

siuras = commands.Bot(command_prefix='!', intents=intents)

@siuras.event
async def on_ready():
    print(f"{siuras.user} ready")

@siuras.command()
async def miał(ctx: commands.Context):
    await ctx.send("miał")

@siuras.command()
async def join(ctx: commands.Context, *, channel_name: str):
    channel = discord.utils.get(ctx.guild.voice_channels, name=channel_name)

    if channel is None:
        await ctx.send("pojebało cie")
        return

    me = ctx.guild.get_member(siuras.user.id)

    if not channel.permissions_for(me).connect:
        await ctx.send("nie")
        return

    vc = ctx.guild.voice_client
    if vc:
        await vc.move_to(channel)
    else:
        await channel.connect()
    
    await ctx.send("git")
    return

@siuras.command()
async def wyjdź(ctx: commands.Context):
    song_queues[ctx.guild.id] = []

    vc = ctx.voice_client
    if vc:
        await vc.disconnect()

    await ctx.send("najgoo")

@siuras.command()
async def zagraj(ctx: commands.Context, url: str):
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            await ctx.send("jak mam grać jak mnie nie ma na kanale")
            return
        
    vc = ctx.voice_client

    queue = get_queue(ctx.guild.id)

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:
        info = ydl.extract_info(url, download=False)

    song = {
        "title": info["title"],
        "url": info["url"]
    }

    queue.append(song)

    await ctx.send("dodane do kolejki")

    if not vc.is_playing():
        await play_next(ctx)

@siuras.command()
async def stop(ctx):
    song_queues[ctx.guild.id] = []
    vc = ctx.voice_client

    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("ok")
    else:
        await ctx.send("nic nie gra dosłownie")

@siuras.command()
async def skip(ctx: commands.Context):
    vc = ctx.voice_client

    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("ok")
    else:
        await ctx.send("nic nie gra")

@siuras.command()
async def skp(ctx: commands.Context):
    q = get_queue(ctx.guild.id)

    if not q:
        await ctx.send("kolejka pusta")
        return

    msg = "\n".join([f"{i+1}. {song['title']}" for i, song in enumerate(q)])
    await ctx.send(f"kolejka:\n{msg}")

@siuras.command()
async def siurek(ctx: commands.Context):
    msg = "\nkomendy:\n".join([cmd.name for cmd in siuras.commands])
    await ctx.send(msg)

@siuras.command()
async def gierda(ctx: commands.Context, *, gierda_amnt: int = None):
    await ctx.send("Kocham Mateusz Gierdewicz")

    if gierda_amnt is None:
        return
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            return
        
    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
    }

    url = "https://www.youtube.com/@gierda9729/videos"

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    videos = info["entries"]

    amount = min(gierda_amnt, len(videos))
    random_videos = random.sample(videos, amount)


    gierdeos = []
    first = True
    for video in random_videos:
        video_url = f"https://www.youtube.com/watch?v={video['id']}"


        with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:
            info = ydl.extract_info(video_url, download=False)

        gierdeo = {
            "title": info["title"],
            "url": info["url"]
        }
        gierdeos.append(gierdeo)

        # to play the video as fast as possible
        if first:
            first = False
            vc = ctx.voice_client

            queue = get_queue(ctx.guild.id)
            queue[:0] = gierdeos
            if vc and vc.is_playing():
                vc.stop()
            else:
                await play_next(ctx)


    queue = get_queue(ctx.guild.id)
    queue[:0] = gierdeos
    

with open("key", "r") as f:
    TOKEN = f.readline().strip()

siuras.run(TOKEN)