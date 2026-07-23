def indoor_voice(message):
    return message.lower()

def main():
    message = input("Please enter a text to be converted to lower case: ")
    print(indoor_voice(message))

main()