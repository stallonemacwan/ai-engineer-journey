
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(plate):
    if len(plate)>6 or len(plate)<2 or not plate[0].isalpha() or not plate[1].isalpha():
        return False
    numbers = ""
    for i in range(len(plate)):
        if plate[i].isalnum() == False:
            return False
        if plate[i].isnumeric():
            numbers = plate[i:]
            break
    if numbers!="" and numbers[0] == '0':
        return False
    for n in numbers:
        if n.isalpha():
            return False
    return True           

main()

