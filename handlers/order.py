import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import BaseStateGroup

import bot_text
from utils.logger import logger


class OrderForm(BaseStateGroup):
    PRODUCT = "order_product"
    QUANTITY = "order_quantity"
    ADDRESS = "order_address"


async def register_handlers(bot: Bot):
    """Регистрирует обработчики оформления заказа"""

    @bot.on.message(text="заказать")
    async def order_start(message: Message):
        logger.info(f"Пользователь {message.from_id} начал оформление заказа")
        await bot.state_dispenser.set(message.peer_id, OrderForm.PRODUCT)
        await message.answer(bot_text.ORDER_ASK_PRODUCT)

    @bot.on.message(state=OrderForm.PRODUCT)
    async def order_product(message: Message):
        product = (message.text or "").strip()
        if not product:
            await message.answer(bot_text.ORDER_ASK_PRODUCT)
            return

        logger.info(f"Пользователь {message.from_id} выбрал товар: {product}")
        await bot.state_dispenser.set(
            message.peer_id,
            OrderForm.QUANTITY,
            product=product
        )
        await message.answer(bot_text.ORDER_ASK_QUANTITY.format(product=product))

    @bot.on.message(state=OrderForm.QUANTITY)
    async def order_quantity(message: Message):
        text = (message.text or "").strip()
        if not text.isdigit() or int(text) <= 0:
            await message.answer(bot_text.ORDER_BAD_QUANTITY)
            return

        quantity = int(text)
        product = message.state_peer.payload.get("product", "товар")

        logger.info(
            f"Пользователь {message.from_id} указал количество: {quantity} для {product}"
        )
        await bot.state_dispenser.set(
            message.peer_id,
            OrderForm.ADDRESS,
            product=product,
            quantity=quantity
        )
        await message.answer(bot_text.ORDER_ASK_ADDRESS)

    @bot.on.message(state=OrderForm.ADDRESS)
    async def order_address(message: Message):
        address = (message.text or "").strip()
        if not address:
            await message.answer(bot_text.ORDER_ASK_ADDRESS)
            return

        payload = message.state_peer.payload
        product = payload.get("product", "товар")
        quantity = payload.get("quantity", 1)

        logger.info(
            f"Пользователь {message.from_id} завершил заказ: "
            f"{product} x{quantity}, адрес: {address}"
        )
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer(
            bot_text.ORDER_DONE.format(
                product=product,
                quantity=quantity,
                address=address
            )
        )