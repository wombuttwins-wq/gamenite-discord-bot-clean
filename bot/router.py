from bot.utils.parsing import parse_pick
from bot.sheets import write_to_sheet

async def handle_message(message, bot):
    text = message.content

    parsed = parse_pick(text)
    if not parsed:
        return

    parsed["capper"] = message.author.display_name
    parsed["date"] = message.created_at.strftime("%Y-%m-%d")

    write_to_sheet(parsed)

    await message.channel.send(f"Logged pick for {parsed['capper']}.")

