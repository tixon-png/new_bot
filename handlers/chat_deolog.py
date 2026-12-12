import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
import bot_text
from utils.logger import logger

async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""
    
    @bot.on.message(action="chat_invite_user")
    async def start_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} добавил пользователя ")
        await message.answer("Добро пожаловать в беседу")