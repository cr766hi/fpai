def get_coin_change(amount, coins):
    """
    Calculates the minimum number of coins needed to make up a given amount
    using dynamic programming.
    """
    # Initialize DP table with amount + 1 (representing infinity)
    # dp[i] will store the minimum coins needed for amount i
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    # Build the table
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != amount + 1 else -1

def main():
    print("--- Coin Change Calculator ---")
    try:
        # User input for coins and target amount
        coin_input = input("Enter coin denominations (separated by space): ")
        coins = [int(c) for c in coin_input.split()]
        target = int(input("Enter target amount: "))

        result = get_coin_change(target, coins)

        if result != -1:
            print(f"Minimum coins required: {result}")
        else:
            print("It is not possible to make the target amount with given coins.")

    except ValueError:
        print("Error: Please enter valid integers.")

if __name__ == "__main__":
    main()