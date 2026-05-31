items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    # Рахуємо співвідношення калорії/вартість
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories']/x[1]['cost'], reverse=True)
    
    selected_items = []
    total_cost = 0
    total_calories = 0
    
    for name, data in sorted_items:
        if total_cost + data['cost'] <= budget:
            selected_items.append(name)
            total_cost += data['cost']
            total_calories += data['calories']
            
    return selected_items, total_calories

def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[name]['cost'] for name in names]
    cals = [items[name]['calories'] for name in names]
    n = len(items)
    
    # DP-таблиця
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for b in range(budget + 1):
            if costs[i-1] <= b:
                dp[i][b] = max(dp[i-1][b], dp[i-1][b - costs[i-1]] + cals[i-1])
            else:
                dp[i][b] = dp[i-1][b]
                
    # Відновлення вибраних страв
    selected_items = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i-1][b]:
            selected_items.append(names[i-1])
            b -= costs[i-1]
            
    return selected_items, dp[n][budget]

# Тестування
budget = 100
print("Жадібний:", greedy_algorithm(items, budget))
print("Динамічний:", dynamic_programming(items, budget))