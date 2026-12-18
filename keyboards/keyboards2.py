from vkbottle import Keyboard, Text, KeyboardButtonColor
import random
# •	PRIMARY (синий) — основные действия.
# •	SECONDARY (серый) — второстепенные.
# •	POSITIVE (зеленый) — согласие, начало, оплата.
# •	NEGATIVE (красный) — удаление, отмена, блокировка."

a = ["one", "two", "three", "thour", "five", "six"]
def get_menu_kb():
    keyboard = Keyboard(one_time=True,inline=False)
    keyboard.add(Text("/help"),
                color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("/start"),
                color=KeyboardButtonColor.POSITIVE)
    keyboard.row()
    keyboard.add(Text("/info"),
                color=KeyboardButtonColor.PRIMARY)
    keyboard.row()
    keyboard.add(Text("/info", payload={"action": "rules"}),
                 color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("бросок", payload={"game": random.choice(a)}))
    
    
    
    
    
    
    return keyboard.get_json()



