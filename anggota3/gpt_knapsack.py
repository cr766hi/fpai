from dataclasses import dataclass


@dataclass
class Item:
    name: str
    weight: int
    value: int


def solve_knapsack(items, capacity):
    item_count = len(items)
    dp = [[0] * (capacity + 1) for _ in range(item_count + 1)]

    for i in range(1, item_count + 1):
        item = items[i - 1]

        for current_capacity in range(capacity + 1):
            if item.weight <= current_capacity:
                include = item.value + dp[i - 1][current_capacity - item.weight]
                exclude = dp[i - 1][current_capacity]
                dp[i][current_capacity] = max(include, exclude)
            else:
                dp[i][current_capacity] = dp[i - 1][current_capacity]

    selected_items = []
    remaining_capacity = capacity

    for i in range(item_count, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            selected_items.append(items[i - 1])
            remaining_capacity -= items[i - 1].weight

    return dp[item_count][capacity], list(reversed(selected_items))


def main():
    items = [
        Item("Laptop", 3, 2000),
        Item("Camera", 1, 1500),
        Item("Headphones", 1, 800),
        Item("Tablet", 2, 1200),
    ]

    capacity = 4

    best_value, chosen_items = solve_knapsack(items, capacity)

    print("Knapsack Capacity:", capacity)
    print("Maximum Value:", best_value)
    print("\nSelected Items:")

    for item in chosen_items:
        print(f"- {item.name} (Weight={item.weight}, Value={item.value})")


if __name__ == "__main__":
    main()