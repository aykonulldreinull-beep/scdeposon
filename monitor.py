import discord
from discord.ext import commands, tasks
import psutil
import datetime

# --- AYARLAR ---
TOKEN = 'TOKEN_BURAYA'
CHANNEL_ID = ID_BURAYA # Raporun düþeceði kanal ID'si
COMMAND_PREFIX = '!'

# Senin verdiðin sunucu bilgileri
IP_ADRESI = 'IP_BURAYA'
PORT = 'PORT_BURAYA'
SURUM = 'SURUM_BURAYA'
# ---------------

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

def get_vds_status():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return cpu, ram

@bot.event
async def on_ready():
    print(f'{bot.user.name} aktif! PREDATOR GAMING izleniyor...')
    auto_server_info.start()
    update_presence.start()

# Botun durumunda CPU/RAM göster (10 sn bir)
@tasks.loop(seconds=10)
async def update_presence():
    cpu, ram = get_vds_status()
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.watching, 
        name=f"CPU: %{cpu} | RAM: %{ram}"
    ))

# 60 Dakikada bir senin istediðin o mesajý atar
@tasks.loop(minutes=60)
async def auto_server_info():
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        cpu, ram = get_vds_status()
        embed = discord.Embed(
            title="?? PREDATOR GAMING SUNUCU BAÐLANTI BÝLGÝLERÝ", 
            color=discord.Color.green(),
            timestamp=datetime.datetime.now()
        )
        embed.add_field(name="?? IP Adresi", value=f"**{IP_ADRESI}**", inline=False)
        embed.add_field(name="?? Baðlantý Noktasý (Bedrock dahil)", value=f"**{PORT}**", inline=False)
        embed.add_field(name="??? Sürüm", value=f"**{SURUM}**", inline=False)
        
        # VDS kullanýmýný da altýna ekliyoruz
        embed.set_footer(text=f"VDS Durumu: CPU %{cpu} | RAM %{ram}")
        
        await channel.send(embed=embed)

# Manuel sorgu komutu
@bot.command()
async def ip(ctx):
    await ctx.send(f"?? **SUNUCU İSMİ**\nIP: `{IP_ADRESI}`\nPort: `{PORT}`\nSürüm: `{SURUM}`")


bot.run(TOKEN)
