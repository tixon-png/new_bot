import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
# from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message
from keyboards.keyboards2 import get_menu_kb
import bot_text

async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""
    
    @bot.on.message(payload={"action": "rules"})
    async def help_payload(message: Message):
       
        await message.answer("Доступные команды: Правила, Помощь, О боте.")
        
        

