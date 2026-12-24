import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from keyboards import keyboards2
from vkbottle.bot import Bot, Message
from random import randint, choice


async def register_handlers(bot: Bot):
    """Игровые обработчики"""

    # --- Кубик ---
    @bot.on.message(text=["Бросок", "Кубик", "бросок", "кубик"])
    async def roll_one_dice(message: Message):
        number = randint(1, 6)
        await message.answer(f"Выпало: {number}")

    @bot.on.message(text=["Бросок <count>", "Кубик <count>"])
    async def handler_many_dice(message: Message, count: str):
        if count.isdigit():
            number = int(count)
            if number == 1:
                await message.answer(f" Выпало: {randint(1, 6)}")
            elif number == 2:
                a, b = randint(1, 6), randint(1, 6)
                await message.answer(f" {a} и {b}\nСумма: {a + b}")
            else:
                await message.answer("Максимум 2 кубика!")
        else:
            await message.answer("Введи число после слова 'Бросок'")

    @bot.on.message(payload={"game": "rps"})
    async def rps_start(message: Message):
        await message.answer(" Выбери: камень, ножницы или бумага")

    @bot.on.message(
        text=["камень", "ножницы", "бумага",
              "Камень", "Ножницы", "Бумага",
              "КАМЕНЬ", "НОЖНИЦЫ", "БУМАГА"]
    )
    async def rps_play(message: Message):
        user = message.text.lower()
        bot_choice = choice(["камень", "ножницы", "бумага"])

        if user == bot_choice:
            result = " Ничья!"
        elif (user == "камень" and bot_choice == "ножницы") or \
             (user == "ножницы" and bot_choice == "бумага") or \
             (user == "бумага" and bot_choice == "камень"):
            result = " Ты победил!"
        else:
            result = "Я победил!"

        await message.answer(
            f"Ты: {user}\nБот: {bot_choice}\n\n{result}"
        )