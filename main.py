import discord

from bot_logic import gen_pass

# Variabel intents menyimpan hak istimewa bot
intents = discord.Intents.default()
# Mengaktifkan hak istimewa message-reading
intents.message_content = True
# Membuat bot di variabel klien dan mentransfernya hak istimewa
client = discord.Client(intents=intents)

@client.event
async def on_ready():
print(f'Kita telah masuk sebagai {client.user}')

@client.event
async def on_message(message):
if message.author == client.user:
return
if message.content.startswith('$halo'):
await message.channel.send("Hi!")
elif message.content.startswith('$bye'):
await message.channel.send("\U0001f642")
else:
await message.channel.send(message.content)

client.run("TOKEN BOT KAMU HARUS ADA DI SINI!")

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

bot.run('token')
