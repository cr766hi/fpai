def longest_common_subsequence(first, second):
    rows = len(first) + 1
    cols = len(second) + 1

    dp = [[0] * cols for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    sequence = []
    i = len(first)
    j = len(second)

    while i > 0 and j > 0:
        if first[i - 1] == second[j - 1]:
            sequence.append(first[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(sequence))


def main():
    string_a = "AGGTAB"
    string_b = "GXTXAYB"

    result = longest_common_subsequence(string_a, string_b)

    print("String A:", string_a)
    print("String B:", string_b)
    print("LCS:", result)
    print("Length:", len(result))


if __name__ == "__main__":
    main()