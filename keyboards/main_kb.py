from vkbottle import Keyboard, Text, KeyboardButtonColor


def get_main_kb():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(
        Text("сыграть", payload={"game": "rps"}),
        color=KeyboardButtonColor.PRIMARY
    )
    
    keyboard.add(
        Text("Помощь", payload={"action": "rules"}),
        color=KeyboardButtonColor.SECONDARY
    )
    keyboard.row()

    keyboard.add(Text("/start"), color=KeyboardButtonColor.POSITIVE)
    keyboard.add(Text("/help"), color=KeyboardButtonColor.PRIMARY)
    keyboard.row()

    keyboard.add(Text("/info"), color=KeyboardButtonColor.PRIMARY)

    return keyboard.get_json()