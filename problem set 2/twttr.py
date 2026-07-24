def main():
    word = input("Input: ")
    output = ""

    for c in word:
        if c not in ('a','e','i','o','u','A','E','I','O','U'):
            output += c
    
    print(f"Output: {output}")

main()