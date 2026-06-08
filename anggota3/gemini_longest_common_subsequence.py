def longest_common_subsequence(text1, text2):
    """
    Finds the length of the longest common subsequence (LCS) 
    between two strings using dynamic programming.
    """
    m = len(text1)
    n = len(text2)

    # Create a 2D table to store lengths of LCS of substrings
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    # Build the dp table in bottom-up fashion
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]

def main():
    print("--- Longest Common Subsequence Calculator ---")
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")

    length = longest_common_subsequence(s1, s2)
    print(f"Length of Longest Common Subsequence: {length}")

if __name__ == "__main__":
    main()