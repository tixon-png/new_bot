import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
from keyboards.keyboards2 import get_menu_kb
import bot_text
from utils.logger import logger


GREETING_PREFIXES = ["привет", "прив", "здаров", "здоров", "здраст", "хай", "hello", "hi", "старт", "ку"]
BAD_WORDS = ["дурак", "тупой", "крыса", "идиот", "питух", "пёс"]
BAD_WORD_ANSWER = "🚫 Пожалуйста, не используйте такие слова."


async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""


    @bot.on.message(text=["keyboard", "клавиатура", "меню"])
    async def start_handler(message: Message):
        await message.answer("Вот доступное меню!", keyboard = get_menu_kb())
        
            
    @bot.on.message(command="start")
    async def start_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} вызвал /start")
        await message.answer(bot_text.START_MESSAGE)

    @bot.on.message(command="help")
    async def help_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} вызвал /help")
        await message.answer(bot_text.HELP_MESSAGE)
        
    @bot.on.message(payload="help")
    async def help_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} вызвал /help")
        await message.answer("Это не помощь вы попали не туда)")

    @bot.on.message(command="info")
    async def info_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} вызвал /info")
        await message.answer(bot_text.INFO_MESSAGE)

    @bot.on.message(text="Мой ID")
    async def id_handler(message: Message):
        user_id = message.from_id
        users = await message.ctx_api.users.get(user_ids=user_id)
        first_name = users[0].first_name
        await message.answer(f"Привет, {first_name}! Вот твой айди - {user_id}")

    @bot.on.message(text=["Пока", "пока", "бб"])
    async def bye_handler(message: Message):
        await message.answer("Досвидания! Бот закрылся.")

    @bot.on.message()
    async def greeting_handler(message: Message):
        text = (message.text or "").lower().strip()

        if any(w in text for w in BAD_WORDS):
            logger.info(f"Пользователь {message.from_id} использовал запрещённые слова: {text}")
            await message.answer(BAD_WORD_ANSWER)
            return

        if any(text.startswith(w) for w in GREETING_PREFIXES):
            await message.answer(bot_text.START_MESSAGE, keyboard=get_menu_kb())
            return

        return False