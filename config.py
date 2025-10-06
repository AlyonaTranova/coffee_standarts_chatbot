from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class BotConfig:
    token: str = os.getenv('BOT_TOKEN')

bot_config = BotConfig()
