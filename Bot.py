
import os
import nextcord
from nextcord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = nextcord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():
    print(f"CTG Bot is online: {bot.user}")


@bot.slash_command(
    name="ping",
    description="Check CTG Bot status"
)
async def ping(interaction: nextcord.Interaction):
    await interaction.response.send_message(
        "💚 C T G Bot is Online!"
    )


if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

bot.run(TOKEN)
