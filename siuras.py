import discord
from discord.ext import commands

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

with open("key", "r") as f:
    TOKEN = f.readline().strip()

siurek.run(TOKEN)