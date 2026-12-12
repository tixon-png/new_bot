import asyncio
from vkbottle.bot import Bot
from config import BOT_TOKEN
from utils.logger import logger
from handlers import start, echo, games, code, moderation, chat_deolog, order, new_model, profile, helper
async def main():
    """Основная функция запуска бота"""

    # Проверка наличия токена (важно для безопасности)
    if not BOT_TOKEN:
        logger.error("❌ BOT_TOKEN не найден! Проверьте файл .env")
        return

    # Создаём бота
    bot = Bot(token=BOT_TOKEN)

    logger.info("🚀 Запуск бота...")

    # Регистрируем все обработчики
    # Порядок важен: echo должен быть последним!
    await helper.register_handlers(bot)
    await order.register_handlers(bot)
    await profile.register_handlers(bot)
    await new_model.register_handlers(bot)
    await chat_deolog.register_handlers(bot)
    await code.register_handlers(bot)
    #await moderation.register_handlers(bot)
    await start.register_handlers(bot)
    await games.register_handlers(bot)
    await echo.register_handlers(bot)
    

    logger.info("✅ Все обработчики зарегистрированы")
    logger.info("🤖 Бот запущен и слушает сообщения...")

    # Запускаем бота
    await bot.run_polling()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("⛔ Бот остановлен пользователем")
    except Exception as e:
        logger.exception(f"💥 Критическая ошибка: {e}")