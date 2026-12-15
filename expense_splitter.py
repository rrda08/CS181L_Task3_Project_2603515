def split_bill(total_amount, people):
    if total_amount < 0:
        raise ValueError("Total amount cannot be negative.")
    if people <= 0:
        raise ValueError("Number of people must be greater than zero.")
    return total_amount / people


def main():
    total_amount = float(input("Enter total bill amount: "))
    people = int(input("Enter number of people: "))

    share = split_bill(total_amount, people)
    print(f"\nEach person pays: {share:.2f}")


if __name__ == "__main__":
    main()
