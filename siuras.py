import discord
from discord.ext import commands
import yt_dlp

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

siurek = commands.Bot(command_prefix='!', intents=intents)
@siurek.event
async def on_ready():
    print(f"{siurek.user} ready")

@siurek.command()
async def miał(ctx: commands.Context):
    await ctx.send("miał")

@siurek.command()
async def join(ctx: commands.Context, *, channel_name: str):
    channel = discord.utils.get(ctx.guild.voice_channels, name=channel_name)

    if channel is None:
        await ctx.send("pojebało cie")
        return

    me = ctx.guild.get_member(siurek.user.id)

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

@siurek.command()
async def leave(ctx: commands.Context):
    vc = ctx.voice_client

    if not vc:
        await ctx.send("NOJAK")
        return
    
    await ctx.send("ok")
    await vc.disconnect()

@siurek.command()
async def zagraj(ctx: commands.Context, url: str):
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            await ctx.send("jak mam grać jak mnie nie ma na kanale")
            return
        
    vc = ctx.voice_client

    with yt_dlp.YoutubeDL(YTDL_OPTIONS) as ydl:
        info = ydl.extract_info(url, download=False)
        stream_url = info["url"]

    source = discord.FFmpegPCMAudio(stream_url, **FFMPEG_OPTIONS)

    if vc.is_playing():
        vc.stop()

    vc.play(source)

    await ctx.send(f"ok")

@siurek.command()
async def stop(ctx):
    vc = ctx.voice_client

    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("ok")
    else:
        await ctx.send("nic nie gra dosłownie")

with open("key", "r") as f:
    TOKEN = f.readline().strip()

siurek.run(TOKEN)