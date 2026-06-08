def fibonacci_dp(n):
    """
    Calculates the nth Fibonacci number using dynamic programming (bottom-up).
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    # Initialize DP table
    dp = [0] * (n + 1)
    dp[1] = 1

    # Fill table
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

def fibonacci_optimized(n):
    """
    Calculates the nth Fibonacci number using dynamic programming (space-optimized).
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1

    prev2, prev1 = 0, 1

    for _ in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1

if __name__ == "__main__":
    print("--- Dynamic Programming: Fibonacci Example ---")
    try:
        num = int(input("Enter the position (n) for Fibonacci: "))
        
        result_dp = fibonacci_dp(num)
        result_opt = fibonacci_optimized(num)
        
        print(f"Fibonacci({num}) using standard DP: {result_dp}")
        print(f"Fibonacci({num}) using optimized DP: {result_opt}")
        
    except ValueError:
        print("Please enter a valid integer.")