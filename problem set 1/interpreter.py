def main():
    code = input("Enter the expression: ")
    x,y,z = code.split(" ")

    match y:
        case "+":
            print(float(int(x) + int(z)))
        case "-":
            print(float(int(x) - int(z)))
        case "*":
            print(float(int(x) * int(z)))
        case "/":
            print(f"{float(int(x) / int(z)):.1f}")

main()