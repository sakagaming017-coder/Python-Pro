import discord
from discord.ext import commands

# import fungsi
from bot_logic import gen_pass

# Variabel intents menyimpan hak istimewa bot
intents = discord.Intents.default()
# Mengaktifkan hak istimewa message-reading
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Kita telah masuk sebagai {bot.user}')

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def halo(ctx):
    await ctx.send("Hi! saya adalah bot python pro")

@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")

@bot.command()
async def generate_pass(ctx):
    await ctx.send(gen_pass(15))

bot.run("MASUKKAN_TOKEN_BOT_KAMU_DI_SINI")
