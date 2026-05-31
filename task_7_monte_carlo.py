import random
import matplotlib.pyplot as plt

def monte_carlo_dice_simulation(num_simulations=100000):
    # Словник для підрахунку частоти кожної суми (від 2 до 12)
    sums_count = {i: 0 for i in range(2, 13)}
    
    for _ in range(num_simulations):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        sums_count[total] += 1
        
    # Розрахунок ймовірностей у відсотках
    probabilities = {s: (count / num_simulations) * 100 for s, count in sums_count.items()}
    return probabilities

def plot_probabilities(probabilities):
    sums = list(probabilities.keys())
    probs = list(probabilities.values())
    
    plt.bar(sums, probs, color='skyblue')
    plt.xlabel('Сума чисел')
    plt.ylabel('Ймовірність (%)')
    plt.title('Імовірності сум двох кубиків (Метод Монте-Карло)')
    plt.xticks(sums)
    plt.show()

# Запуск
simulated_probs = monte_carlo_dice_simulation()
print("Сума | Ймовірність")
for s, p in simulated_probs.items():
    print(f"{s:4} | {p:.2f}%")

plot_probabilities(simulated_probs)