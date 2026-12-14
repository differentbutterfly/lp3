def knapsack(val, wt, n, W):
    dp = [[0] * (W + 1) for i in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if wt[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
            else:
                dp[i][w] = max(dp[i - 1][w], val[i - 1] + dp[i - 1][w - wt[i - 1]])

    return dp


def print_table(dp, n, W):
    for i in range(n + 1):
        for w in range(W + 1):
            print(dp[i][w], end="\t")
        print()


values = []
weight = []
n = 0

while True:
    print("\n1. Enter values and weights")
    print("2. Solve")
    print("3. Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        values = []
        weight = []
        n = int(input("Enter no. of items: "))
        for i in range(n):
            values.append(int(input("Item " + str(i + 1) + " value: ")))
            weight.append(int(input("Item " + str(i + 1) + " weight: ")))

    elif ch == 2:
        W = int(input("Enter capacity: "))
        dp = knapsack(values, weight, n, W)
        print_table(dp, n, W)
        print("Max value:", dp[n][W])

    elif ch == 3:
        break

    else:
        print("Invalid choice")