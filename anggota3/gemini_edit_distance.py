def edit_distance(str1, str2):
    """
    Calculates the Levenshtein distance between two strings using 
    dynamic programming.
    """
    m = len(str1)
    n = len(str2)

    # Create a table to store results of subproblems
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    # Fill the table in bottom-up manner
    for i in range(m + 1):
        for j in range(n + 1):
            # If str1 is empty, insert all characters of str2
            if i == 0:
                dp[i][j] = j
            # If str2 is empty, remove all characters of str1
            elif j == 0:
                dp[i][j] = i
            # If last characters are same, ignore last char and recurse
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            # If last character is different, consider all possibilities
            else:
                dp[i][j] = 1 + min(
                    dp[i][j - 1],    # Insert
                    dp[i - 1][j],    # Remove
                    dp[i - 1][j - 1] # Replace
                )

    return dp[m][n]

def main():
    print("--- Edit Distance Calculator ---")
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    
    distance = edit_distance(s1, s2)
    print(f"The edit distance between '{s1}' and '{s2}' is: {distance}")

if __name__ == "__main__":
    main()