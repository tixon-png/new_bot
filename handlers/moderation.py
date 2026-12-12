import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
import bot_text
from utils.logger import logger


bad_word = {"крыса", "идиот", "питух", "пёс"}
def bad_words(message: Message):
    text = (message.text or "").lower()
    return any(word in text for word in bad_word)

async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""

    @bot.on.message(func=bad_words)
    async def start_bed_words(message: Message):
            logger.info(f"Пользователь {message.from_id} использовал зарещённое слово")
            await message.answer(f"Пользователь {message.from_id} {bot_text.BAD_WORDS}")