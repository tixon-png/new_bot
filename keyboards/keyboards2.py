from vkbottle import Keyboard, Text, KeyboardButtonColor

def get_menu_kb():
    keyboard = Keyboard(one_time=True, inline=False)

    keyboard.add(Text("/help",payload={"help": "rules"}), color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("/start"), color=KeyboardButtonColor.POSITIVE)
    keyboard.row()

    keyboard.add(Text("/info"), color=KeyboardButtonColor.PRIMARY)
    keyboard.row()

    keyboard.add(
        Text("сыграть", payload={"game": "rps"}),
        color=KeyboardButtonColor.PRIMARY
    )
    
    

    return keyboard.get_json()