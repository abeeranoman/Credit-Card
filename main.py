from creditcard import CreditCard
#INTERACTIVE TESTER:
card_num = input("Enter your card number (12 digits): ")
name = input("Enter your name: ")

# Start with zero debt
card = CreditCard(name, card_num)

print(f"\nWelcome, {card.name}!")
print(f"Your card number: {card.masked_card()}")
print(f"Your current debt: {card.debt}")
print(f"Your credit limit: {card.limit}\n")

while True:
    print("Choose an option:")
    print("1 - Spend (Debit)")
    print("2 - Pay (Credit)")
    print("3 - Show debt")
    print("4 - Exit")

    choice = input("Enter option: ")

    if choice == "1":
        amt = int(input("Enter amount to spend: "))
        print(card.debit(amt))
    elif choice == "2":
        amt = int(input("Enter amount to pay: "))
        print(card.credit(amt))
    elif choice == "3":
        print(f"Current debt: {card.debt}")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")

    print("\n")  # Just for spacing
