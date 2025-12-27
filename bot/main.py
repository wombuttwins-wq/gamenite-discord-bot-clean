import discord
from discord.ext import commands
from bot.config import load_config
from bot.router import handle_message

# Load environment variables (Discord token, etc.)
config = load_config()

# Discord intents (required to read messages)
intents = discord.Intents.default()
intents.message_content = True

# Create bot instance
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")

@bot.event
async def on_message(message):
    # Ignore messages from bots (including itself)
    if message.author.bot:
        return

    # Route the message to your handler
    await handle_message(message, bot)

    # Allow commands to still work
    await bot.process_commands(message)

# Start the bot
bot.run(config["DISCORD_TOKEN"])
