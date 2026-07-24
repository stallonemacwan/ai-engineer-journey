def main():
    change_owed = -50
    amount_due = 50
    while change_owed<0:
        coin_inserted = int(input("Insert coin: "))
        if coin_inserted in (5, 10, 25):
            amount_due = amount_due - coin_inserted
            change_owed += coin_inserted
            if amount_due>0:
                print(f"Amount Due: {amount_due}")
        else:
            continue
    print(f"Change Owed: {change_owed}")

main()