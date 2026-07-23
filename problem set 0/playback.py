def playback(message):
    return message.replace(" ", "...")

def main():
    message = input("Please enter a text: ")
    print(playback(message))

main()