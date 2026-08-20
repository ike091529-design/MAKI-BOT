import discord
from discord.ext import commands
import os
from keep_alive import keep_alive

# トークンの設定
TOKEN = os.getenv('BOT_TOKEN')

# Intentsの定義と設定
intents = discord.Intents.default()
intents.message_content = True

# Botの初期化
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.display_name}!")

# Replitなどの環境で24時間稼働させるための keep_alive
keep_alive()

# Botの起動
bot.run(TOKEN)
