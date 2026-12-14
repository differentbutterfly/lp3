def knapsack(profit, weight, capacity):

    n = len(profit)

    order = sorted(range(n), key=lambda i: profit[i] / weight[i], reverse=True)

    totalProfit = 0.0
    remWeight = capacity

    for i in order:
        if remWeight == 0:
            break
        if weight[i] <= remWeight:
            print(f"Item {i+1} (ratio {profit[i]/weight[i]:.2f}) --> full")
            totalProfit += profit[i]
            remWeight -= weight[i]
        else:
            frac = remWeight / weight[i]
            print(f"Item {i+1} (ratio {profit[i]/weight[i]:.2f}) --> fraction {frac:.2f}")
            totalProfit += frac * profit[i]
            remWeight = 0

    return totalProfit


def main():
    profit = []
    weight = []

    while True:
        print("\n1. Enter profit and weight")
        print("2. Enter capacity and calculate")
        print("3. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            profit = []
            weight = []
            n = int(input("Enter no. of items: "))
            for i in range(n):
                p = int(input(f"Enter profit for item {i+1}: "))
                w = int(input(f"Enter weight for item {i+1}: "))
                profit.append(p)
                weight.append(w)
        elif ch == 2:
            cap = int(input("Enter capacity: "))
            total = knapsack(profit, weight, cap)
            print("Total profit:", total)
        elif ch == 3:
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()