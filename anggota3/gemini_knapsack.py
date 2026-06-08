def knapsack(capacity, weights, values, n):
    """
    Solves the 0/1 Knapsack problem using dynamic programming.
    
    capacity: Maximum weight the knapsack can hold
    weights: List of item weights
    values: List of item values
    n: Number of items
    """
    # Create a 2D array to store the maximum value for each subproblem
    # dp[i][w] stores the maximum value that can be attained with 
    # weight limit 'w' using the first 'i' items.
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build the table dp[][] in bottom-up manner
    for i in range(n + 1):
        for w in range(capacity + 1):
            if i == 0 or w == 0:
                dp[i][w] = 0
            elif weights[i - 1] <= w:
                # Max of including the item or excluding it
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                # Item weight exceeds current capacity, exclude it
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]

def main():
    print("--- 0/1 Knapsack Problem Solver ---")
    try:
        # Example data:
        # Values of items
        values = [60, 100, 120]
        # Weights of items
        weights = [10, 20, 30]
        # Maximum capacity of knapsack
        capacity = 50
        n = len(values)

        max_value = knapsack(capacity, weights, values, n)
        
        print(f"Item values: {values}")
        print(f"Item weights: {weights}")
        print(f"Knapsack capacity: {capacity}")
        print(f"Maximum value in Knapsack: {max_value}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()