def faces(message):
    return message.replace(":)","🙂").replace(":(","🙁")

def main():
    message = input("Please enter a text: ")
    print(faces(message))

main()