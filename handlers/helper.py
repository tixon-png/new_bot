import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from keyboards.keyboards2 import get_menu_kb
from vkbottle.bot import Bot, Message
import bot_text

async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""

    @bot.on.message(text="меню")
    async def start_handler(message: Message):
        await message.answer("Выберети действие",keyboard = get_menu_kb())

   