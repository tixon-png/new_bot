from vkbottle import Keyboard, Text, KeyboardButtonColor
# •	PRIMARY (синий) — основные действия.
# •	SECONDARY (серый) — второстепенные.
# •	POSITIVE (зеленый) — согласие, начало, оплата.
# •	NEGATIVE (красный) — удаление, отмена, блокировка."
def get_menu_kb():
    keyboard = Keyboard()
    keyboard.add(Text("/help"),
                color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("/start"),
                color=KeyboardButtonColor.POSITIVE)
    keyboard.row()
    keyboard.add(Text("/info"),
                color=KeyboardButtonColor.PRIMARY)
    
    
    
    
    
    
    
    
    return keyboard.get_json()



