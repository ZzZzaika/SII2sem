import numpy as np
import random
import matplotlib.pyplot as plt
from itertools import product

N = 10  # Тут поля
k = 5  # А тут культуры

# Здесь определение урожайности (т/га) и стоимости культур (руб/т)
crops = [
    {"name": "Пшеница", "yield": 3.7, "cost": 13000},
    {"name": "Рис", "yield": 6.1, "cost": 24100},
    {"name": "Кукуруза", "yield": 5.2, "cost": 14100},
    {"name": "Ячмень", "yield": 4.1, "cost": 14600},
    {"name": "Рожь", "yield": 3.4, "cost": 13355},
]

# Настройки геналгоритма
population_size = 100
generations = 100
crossover_rate = 0.5
mutation_rate = 0.5

def fitness(solution): # Оценка приспособленности
    total_yield = sum(crops[solution[i]]["yield"] for i in range(N))
    total_cost = sum(crops[solution[i]]["cost"] for i in range(N))
    return total_yield / (total_cost + 1), total_yield, total_cost

def initialize_population(): # Генерация популяции
    return [np.random.randint(0, k, N) for _ in range(population_size)]

def selection(population): # Селекция
    scores = [fitness(individual)[0] for individual in population]
    selected_indices = np.argsort(scores)[-population_size//2:]
    return [population[i] for i in selected_indices]

# Три метода кроссовера
def single_point_crossover(parent1, parent2):
    point = random.randint(1, N-1)
    child1 = np.concatenate((parent1[:point], parent2[point:]))
    child2 = np.concatenate((parent2[:point], parent1[point:]))
    return child1, child2

def two_point_crossover(parent1, parent2):
    points = sorted(random.sample(range(1, N), 2))
    child1 = np.empty(N, dtype=int)
    child1[:points[0]] = parent1[:points[0]]
    child1[points[0]:points[1]] = parent2[points[0]:points[1]]
    child1[points[1]:] = parent1[points[1]:]
    
    child2 = np.empty(N, dtype=int)
    child2[:points[0]] = parent2[:points[0]]
    child2[points[0]:points[1]] = parent1[points[0]:points[1]]
    child2[points[1]:] = parent2[points[1]:]
    
    return child1, child2

def uniform_crossover(parent1, parent2):
    child1 = np.where(np.random.rand(N) > 0.5, parent1, parent2)
    child2 = np.where(np.random.rand(N) > 0.5, parent2, parent1)
    return child1, child2

# Три метода мутаций
def inversion_mutation(individual):
    start, end = sorted(random.sample(range(N), 2))
    individual[start:end] = individual[start:end][::-1]
    return individual

def swap_mutation(individual):
    indices = random.sample(range(N), 2)
    individual[indices[0]], individual[indices[1]] = individual[indices[1]], individual[indices[0]]
    return individual

def bit_flip_mutation(individual):
    index = random.randint(0, N-1)
    individual[index] = random.randint(0, k-1)
    return individual

# Сам генетический алгоритм
def genetic_algorithm(crossover_method, mutation_method):
    population = initialize_population()
    best_fitness_history = []

    for _ in range(generations):
        selected = selection(population)
        next_population = selected.copy()

        while len(next_population) < population_size:
            parent1, parent2 = random.sample(selected, 2)

            # Кроссовер с вероятностью crossover_rate
            if random.random() < crossover_rate:
                child1, child2 = crossover_method(parent1, parent2)
            else:
                child1, child2 = parent1.copy(), parent2.copy()

            # Мутация с вероятностью mutation_rate
            if random.random() < mutation_rate:
                child1 = mutation_method(child1)
            if random.random() < mutation_rate:
                child2 = mutation_method(child2)

            next_population.append(child1)
            next_population.append(child2)

        population = next_population[:population_size]
        best_solution = max(population, key=lambda ind: fitness(ind)[0])
        best_fitness_history.append(fitness(best_solution))

    # Возвращаем лучший индивид и историю фитнеса
    best_overall = max(population, key=lambda ind: fitness(ind)[0])
    return best_overall, best_fitness_history

# Полный перебор
def brute_force():
    best_solution = None
    best_fit = -1
    for combination in product(range(k), repeat=N):
        fit, total_yield, total_cost = fitness(combination)
        if fit > best_fit:
            best_fit = fit
            best_solution = (combination, fit, total_yield, total_cost)
    return best_solution

crossover_methods = {
    "Одноточечное": single_point_crossover,
    "Двухточечное": two_point_crossover,
    "Равномерное": uniform_crossover,
}

mutation_methods = {
    "Инвертирование": inversion_mutation,
    "Обмен": swap_mutation,
    "Замена": bit_flip_mutation,
}

plt.figure(figsize=(12, 8))

# Проведение экспериментов
for crossover_name, crossover_func in crossover_methods.items():
    for mutation_name, mutation_func in mutation_methods.items():
        best_individual, scores = genetic_algorithm(crossover_func, mutation_func)
        plt.plot([i[0] for i in scores], label=f"{crossover_name}, {mutation_name}")

# Лучшее решение через ГА (лучший из всех экспериментов)
best_ga_solution, _ = genetic_algorithm(single_point_crossover, inversion_mutation)
fit_ga, y_ga, cost_ga = fitness(best_ga_solution)
print("Генетический алгоритм:")
print("Лучшее решение:", best_ga_solution)
print("Лучший фитнес:", fit_ga)
print("Наилучший урожай:", y_ga, "т.")
print("Наименьшая стоимость:", cost_ga, "руб.")

# Лучшее решение через полный перебор
bf_solution, bf_fit, bf_yield, bf_cost = brute_force()
print("\nПолный перебор:")
print("Лучшее решение:", bf_solution)
print("Лучший фитнес:", bf_fit)
print("Наилучший урожай:", bf_yield, "т.")
print("Наименьшая стоимость:", bf_cost, "руб.")

plt.title("Генетический алгоритм")
plt.xlabel("Поколение")
plt.ylabel("Лучший fitness")
plt.legend()
plt.grid()
plt.show()