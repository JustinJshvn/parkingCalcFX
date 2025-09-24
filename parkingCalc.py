def calculate_estimate(hours):
    """Fx Sudirman Car Parking Fee Calculation."""
    if hours <= 0:
        return 0
    elif hours == 1:
        return 5000
    else:
        return 5000 + (hours - 1) * 4000


data = {
    "Monday":    {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Tuesday":   {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Wednesday": {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Thursday":  {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Friday":    {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Saturday":  {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
    "Sunday":    {"eta_hours": 0, "estimated_price": 0, "actual_price": 0},
}

for day in data.keys():
    hours = int(input(f"How many hours is {day} class? (0 if no class): "))
    data[day]["eta_hours"] = hours
    data[day]["estimated_price"] = calculate_estimate(hours)

    if hours > 0:
        actual = int(input(f"How much did you actually pay on {day} (Rp): "))
        data[day]["actual_price"] = actual
    else:
        data[day]["actual_price"] = 0

print("\n=== ETA Parking (Hours) ===")
for day, info in data.items():
    hourLOL = str(info['eta_hours']) + " hour" if info['eta_hours'] == 1 else str(info['eta_hours']) + " hours" if info['eta_hours'] > 1 else "no class"
    print(f"{day}: {hourLOL}")

print("\n=== Estimated Parking Cost ===")
for day, info in data.items():
    print(f"{day}: Rp. {info['estimated_price']}")

sorted_by_cost = list(data.items())

n = len(sorted_by_cost)
for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_by_cost[j][1]["estimated_price"] < sorted_by_cost[j + 1][1]["estimated_price"]:
            sorted_by_cost[j], sorted_by_cost[j + 1] = sorted_by_cost[j + 1], sorted_by_cost[j]

print("\n=== Ranking Day (Expensive → Cheapest) ===")
for day, info in sorted_by_cost:
    print(f"{day}: Rp. {info['estimated_price']}")


print("\n=== Comparison Estimation vs Actual ===")
for day, info in data.items():
    print(f"{day}: Estimated Rp{info['estimated_price']} | Actual Rp{info['actual_price']}")

print("\n=== Accuracy Estimation vs Actual ===")
for day, info in data.items():
    diff = abs(info["estimated_price"] - info["actual_price"])
    info["accuracy_error"] = diff
    print(f"{day}: Diff Rp{diff}")

sorted_by_accuracy = list(data.items()) 

n = len(sorted_by_accuracy)
for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_by_accuracy[j][1]["accuracy_error"] > sorted_by_accuracy[j + 1][1]["accuracy_error"]:
            sorted_by_accuracy[j], sorted_by_accuracy[j + 1] = sorted_by_accuracy[j + 1], sorted_by_accuracy[j]

print("\nBest accuracy:", sorted_by_accuracy[0][0])
print("Worst accuracy:", sorted_by_accuracy[-1][0])