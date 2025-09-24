# lrs.py
def lrs(S):
    n = len(S)
    dp = [[0]*(n+1) for _ in range(n+1)]
    direction = [['']*(n+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for j in range(1, n+1):
            if S[i-1] == S[j-1] and i != j:
                dp[i][j] = dp[i-1][j-1] + 1
                direction[i][j] = '↖'
            else:
                if dp[i-1][j] >= dp[i][j-1]:
                    dp[i][j] = dp[i-1][j]
                    direction[i][j] = '↑'
                else:
                    dp[i][j] = dp[i][j-1]
                    direction[i][j] = '←'

    i, j = n, n
    lrs_str = []
    while i > 0 and j > 0:
        if direction[i][j] == '↖':
            lrs_str.append(S[i-1])
            i -= 1
            j -= 1
        elif direction[i][j] == '↑':
            i -= 1
        else:
            j -= 1

    lrs_str.reverse()

    print("Cost matrix (lengths):")
    for row in dp:
        print(row)
    print("\nDirection matrix:")
    for row in direction:
        print(row)

    return dp[n][n], ''.join(lrs_str)

if __name__ == "__main__":
    S = "AABCBDC"

    lrs_length, lrs_sequence = lrs(S)
    print(f"\nFinal LRS length: {lrs_length}")
    print(f"LRS: {lrs_sequence}")
