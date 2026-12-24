import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
import bot_text
from utils.logger import logger

id = 737210020
admins = [737210020]

BAD_WORDS = ["дурак", "тупой", "крыса", "идиот", "питух", "пёс"]

stats = {
    "messages": 0,
    "buttons": 0,
    "violations": 0,
    "new_members": 0,
    "violators": set()
}


def contains_bad_word(message: Message):
    if message.text:
        for word in BAD_WORDS:
            if word in message.text.lower():
                return True
    return False


async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""

    @bot.on.message(action="chat_invite_user")
    async def start_handler(message: Message):
        stats["new_members"] = stats["new_members"] + 1
        await message.answer("Добро пожаловать в беседу")

    @bot.on.message(payload={"action": "rules"})
    async def rules_by_payload(message: Message):
        stats["buttons"] = stats["buttons"] + 1
        await message.answer(bot_text.START_MESSAGE)

    @bot.on.message(text="привет")
    async def hello_handler(message: Message):
        stats["messages"] = stats["messages"] + 1
        print(stats["messages"])
        await message.answer("йоу братан")

    @bot.on.message(text="статистика")
    async def stats_handler(message: Message):
        stats["messages"] = stats["messages"] + 1
        print(stats["messages"])
        if message.from_id in admins:
            await message.answer(
                f"статистика\n"
                f"кол. сообщений: {stats['messages']}\n"
                f"кол. нажатий кнопок: {stats['buttons']}\n"
                f"кол. нарушений: {stats['violations']}\n"
                f"кол. новых участников: {stats['new_members']}\n"
                f"кол. нарушителей: {len(stats['violators'])}"
            )
        else:
            await message.answer("доступ вам закрыт")

    @bot.on.message(func=contains_bad_word)
    async def warning(message: Message):
        stats["messages"] = stats["messages"] + 1
        stats["violations"] = stats["violations"] + 1
        stats["violators"].add(message.from_id)
        await message.answer("Пожалуйста, не используйте запрещённые слова")

    @bot.on.message()
    async def all_handler(message: Message):
        stats["messages"] = stats["messages"] + 1
        print(stats["messages"])
        await message.answer("не знаю команду")