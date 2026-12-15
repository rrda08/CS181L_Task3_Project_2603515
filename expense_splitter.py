def calculate_total_with_tip(amount, tip_percent):
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    if tip_percent < 0:
        raise ValueError("Tip percentage cannot be negative.")
    return amount + (amount * tip_percent / 100)


def split_bill(total_amount, people):
    if total_amount < 0:
        raise ValueError("Total amount cannot be negative.")
    if people <= 0:
        raise ValueError("Number of people must be greater than zero.")
    return total_amount / people


def main():
    try:
        total_amount = float(input("Enter total bill amount: "))
        tip_percent = float(input("Enter tip percentage (0 if none): "))
        people = int(input("Enter number of people: "))

        final_total = calculate_total_with_tip(total_amount, tip_percent)
        share = split_bill(final_total, people)

        print(f"\nTotal with tip: {final_total:.2f}")
        print(f"Each person pays: {share:.2f}")
    except ValueError as err:
        print(f"Input Error: {err}")


if __name__ == "__main__":
    main()
