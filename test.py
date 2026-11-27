import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from keyboards.main_kb import get_main_keyboard
from vkbottle.bot import Bot, Message 
import bot_text
from utils.logger import logger
from dotenv import load_dotenv
from vkbottle import Bot, BaseStateGroup


load_dotenv()

Bot_Token = os.getenv("MY_TOKEN")

bot = Bot(token=Bot_Token)

class Survey(BaseStateGroup):
    NAME = "name"
    AGE = "age"
    CITY = "city"

@bot.on.message(text="анкета")
async def start_survey(message: Message):
    await bot.state_dispenser.set(
        message.peer_id,
        Survey.NAME
    )
    await message.answer("Как вас зовут?")
    
@bot.on.message(state=Survey.NAME)
async def got_name(message: Message):
    await bot.state_dispenser.set(
        message.peer_id,
        Survey.AGE,
        name=message.text # Сохраняем имя
    )
    await message.answer("Сколько вам лет?")
    
@bot.on.message(state=Survey.AGE)
async def got_age(message: Message):
    name = message.state_peer.payload["name"] #мы получаем имя из прощлого шага
    await bot.state_dispenser.set(
        message.peer_id,
        Survey.CITY,
        name = name,
        age=message.text # Сохраняем возраст
    )
    await message.answer("Где вы живёте?")
   
@bot.on.message(state=Survey.CITY)
async def got_city(message: Message):
    data = message.state_peer.payload #мы получаем все сохранённые данные
    name = data["name"]
    age = data["age"]
    city = message.text
    await message.answer(f"Ваша анкета принета. ваше имя {name},\
        ваш возраст {age},\
            и ваше место проживания {city}")
    await bot.state_dispenser.delete(message.peer_id)
    
@bot.on.message(command="start")
async def start_handler(message: Message):
    logger.info(f"Пользователь {message.from_id} вызвал /start")
    await message.answer(bot_text.START_MESSAGE)

   
print("Бот запустился")
bot.run()

