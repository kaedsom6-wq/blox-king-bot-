import discord
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"BLOX KING BOT conectado: {bot.user}")

@bot.command()
async def loja(ctx):
    embed = discord.Embed(
        title="👑 BLOX KING STORE",
        description="Bem-vindo à nossa loja!",
        color=discord.Color.gold()
    )
    embed.add_field(name="🛒 Catálogo", value="Em breve!", inline=False)
    await ctx.send(embed=embed)
 
bot.run(os.getenv("DISCORD_TOKEN"))
