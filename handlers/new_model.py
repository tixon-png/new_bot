import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import BaseStateGroup

import bot_text
from utils.logger import logger


class OrderForm(BaseStateGroup):
    NAME = "name"
    AGE = "age"
    CITY = "city"
    SCHOOL = "school"


async def register_handlers(bot: Bot):
    """Регистрирует обработчики оформления заказа"""

    @bot.on.message(text="анкета")
    async def order_start(message: Message):
        await bot.state_dispenser.set(message.peer_id, OrderForm.NAME)
        await message.answer("Как вас имя?")
        
    @bot.on.message(text=["отмена","выход"])
    async def order_start(message: Message):
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Вы вышли из анкеты!")

    @bot.on.message(state=OrderForm.NAME)
    async def order_name(message: Message):
        if not message.text.isalpha():
            await message.answer("Вы ввели несуществующее имя!!")
            return

        await bot.state_dispenser.set(
            message.peer_id,
            OrderForm.AGE,
            name=message.text
        )
        await message.answer("Сколько вам лет?")

    @bot.on.message(state=OrderForm.AGE)
    async def order_age(message: Message):
        if not message.text.isdigit() or int(message.text) <= 0:
            await message.answer("Вы неправильно ввели данные!!")
            return

        name = message.state_peer.payload["name"]
        age = int(message.text)

        await bot.state_dispenser.set(
            message.peer_id,
            OrderForm.CITY,
            name=name,
            age=age
        )
        await message.answer("Введите ваш город, в котором вы проживаете.")

    @bot.on.message(state=OrderForm.CITY)
    async def order_city(message: Message):
        if not message.text.strip():
            await message.answer("Вы ввели неправильные данные!!")
            return

        city = message.text
        payload = message.state_peer.payload
        name = payload["name"]
        age = payload["age"]

        await bot.state_dispenser.set(
            message.peer_id,
            OrderForm.SCHOOL,
            name=name,
            age=age,
            city=city
        )
        await message.answer("Введите место, в котором вы обучаетесь либо работаете!!")

    @bot.on.message(state=OrderForm.SCHOOL)
    async def order_school(message: Message):
        if not message.text.strip():
            await message.answer("Вы ввели неправильные данные!!")
            return

        payload = message.state_peer.payload
        name = payload["name"]
        age = payload["age"]
        city = payload["city"]
        school = message.text

        await bot.state_dispenser.delete(message.peer_id)
        await message.answer(
            bot_text.ORDER_DONE.format(
                name=name,
                age=age,
                city=city,
                school=school
            )
        )