import discord
from discord.ext import commands, tasks
from mcstatus import JavaServer

DISCORD_TOKEN = "MTQ2NDQyMDI1OTAxMTIzMTg5NQ.GQQ0UW.Zc1Hcx2DV0SNaVYJ9q5tWfrVJusk97nd46M71s"
MC_SERVER_IP = "c16.play2go.cloud"
MC_SERVER_PORT = 20023
CHANNEL_ID = 1463060154575622308


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


def get_server_status():
    try:
        server = JavaServer(MC_SERVER_IP, MC_SERVER_PORT)
        status = server.status()
        return {
            "online": True,
            "players": status.players.online,
            "max": status.players.max,
            "version": status.version.name,
            "latency": round(status.latency)
        }
    except:
        return {"online": False}

@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")
    update_status.start()

@bot.command()
async def mc(ctx):
    data = get_server_status()

    if not data["online"]:
        await ctx.send("🔴 **Сервер OFFLINE**")
        return

    await ctx.send(
        f"🟢 **Сервер ONLINE**\n"
        f"👥 Игроки: **{data['players']} / {data['max']}**\n"
        f"📦 Версия: **{data['version']}**\n"
        f"📡 Пинг: **{data['latency']} ms**"
    )

@tasks.loop(minutes=5)
async def update_status():
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        return

    data = get_server_status()

    if not data["online"]:
        await channel.send("🔴 **Minecraft сервер OFFLINE**")
    else:
        await channel.send(
            f"🟢 **Minecraft сервер ONLINE**\n"
            f"👥 **{data['players']} / {data['max']}** игроков"
        )

bot.run(DISCORD_TOKEN)
