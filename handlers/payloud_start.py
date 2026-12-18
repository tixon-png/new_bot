from vkbottle.bot import Bot, Message


async def register_handlers(bot: Bot):
    """Обработчики payload-кнопок"""

    @bot.on.message(payload={"action": "rules"})
    async def rules_payload(message: Message):
        await message.answer(
            " Правила чата:\n"
            "1. Не спамить\n"
            "2. Не оскорблять\n"
            "3. Уважать друг друга"
        )