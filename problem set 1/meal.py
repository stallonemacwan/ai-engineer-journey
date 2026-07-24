def main():
   # time = input("What time is it?")
    time = "7:00"
    
    print(convert(time))
    Hour, minutes = time.split(":")
    minutes = int(minutes)*100/60
    if (int(Hour) == 7) or (int(Hour)==8 and minutes==0):
        print("breakfast time")
    elif (int(Hour) == 12) or (int(Hour)==13 and minutes==0):
        print("lunch time")
    elif (int(Hour) == 18) or (int(Hour)==19 and minutes==0):
        print("dinner time")

def convert(time):
    Hour, minutes = time.split(":")
    minutes = int(minutes)*100/60
    return f"{float(Hour) + float(minutes/100):.2f}"

main()


