import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import BaseStateGroup


class ProfileForm(BaseStateGroup):
    NAME = "profile_name"
    AGE = "profile_age"
    ACTIVITY = "profile_activity"
    CITY = "profile_city"


async def register_handlers(bot: Bot):
    """Регистрирует обработчики анкеты"""

    @bot.on.message(text="анкета работа")
    async def profile_start(message: Message):
        await bot.state_dispenser.set(message.peer_id, ProfileForm.NAME)
        await message.answer("Как вас зовут?")

    # Команда отмены — сбрасывает состояние
    @bot.on.message(text=["отмена", "выход"])
    async def profile_cancel(message: Message):
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Вы вышли из анкеты!")

    @bot.on.message(state=ProfileForm.NAME)
    async def profile_name(message: Message):
        name = (message.text or "").strip()

        if len(name) < 3 or any(ch.isdigit() for ch in name) or not any(ch.isalpha() for ch in name):
            await message.answer("Имя должно быть не короче 3 символов и не содержать цифр.")
            return

        await bot.state_dispenser.set(
            message.peer_id,
            ProfileForm.AGE,
            name=name
        )
        await message.answer("Сколько вам лет?")

    @bot.on.message(state=ProfileForm.AGE)
    async def profile_age(message: Message):
        text = (message.text or "").strip()

        if not text.isdigit() or int(text) < 18:
            await message.answer("Возраст должен быть числом и не меньше 18.")
            return

        age = int(text)
        name = message.state_peer.payload.get("name", "")

        await bot.state_dispenser.set(
            message.peer_id,
            ProfileForm.ACTIVITY,
            name=name,
            age=age
        )
        await message.answer("Введите ваш вид деятельности.")

    @bot.on.message(state=ProfileForm.ACTIVITY)
    async def profile_activity(message: Message):
        activity = (message.text or "").strip()

        if len(activity) < 3:
            await message.answer("Вид деятельности должен быть не короче 3 символов.")
            return

        payload = message.state_peer.payload
        name = payload.get("name", "")
        age = payload.get("age", 0)

        await bot.state_dispenser.set(
            message.peer_id,
            ProfileForm.CITY,
            name=name,
            age=age,
            activity=activity
        )
        await message.answer("Введите ваш город.")

    @bot.on.message(state=ProfileForm.CITY)
    async def profile_city(message: Message):
        city = (message.text or "").strip()

        if len(city) < 2:
            await message.answer("Город должен быть не короче 2 символов.")
            return

        payload = message.state_peer.payload
        name = payload.get("name", "")
        age = payload.get("age", 0)
        activity = payload.get("activity", "")

        await bot.state_dispenser.delete(message.peer_id)

        await message.answer(
            "✅ Анкета заполнена!\n\n"
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Вид деятельности: {activity}\n"
            f"Город: {city}"
        )