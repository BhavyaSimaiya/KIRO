from assistant.voice import VoiceEngine
from assistant.brain import think

voice = VoiceEngine()

print("=== AGNEYA ===")

while True:

    command = input("You : ")

    if command.lower() == "exit":
        break

    response = think(command)

    print("Agneya :", response)