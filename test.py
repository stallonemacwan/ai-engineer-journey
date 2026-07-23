def area(length,width):
    return length*width

emoticon="v.v"

def say(message):
    print(message + " " +emoticon)

def main():
    alarm =1741604400
    timezone="Central Time"

    alarm+=300

    house = area(50,20)
    yard = area(100,50)
    total = house + yard

    global emoticon
    say("Is anyone there?" +emoticon)
    emoticon=":("
    say("Oh Hi! " +emoticon)

    print(total)
    print(str(alarm) +" in " +timezone)

main()
