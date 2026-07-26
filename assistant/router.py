from assistant.registry import COMMANDS


def execute(command):

    for keyword, (action, response) in COMMANDS.items():
        if keyword in command:
            action()
            return response

    return "Sorry, I don't know that command yet."