from dotenv import load_dotenv
import os

def load_config():
    load_dotenv()
    return {
        "DISCORD_TOKEN": os.getenv("DISCORD_TOKEN"),
        "GOOGLE_SHEET_ID": os.getenv("GOOGLE_SHEET_ID")
    }
