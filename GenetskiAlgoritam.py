import random
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score


data = load_breast_cancer()
X = data.data
y = data.target


def fitness(individual):
    n_estimators = int(individual[0])
    max_depth = int(individual[1])
    min_samples_leaf = int(individual[2])

    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_leaf=min_samples_leaf,
        random_state=42
    )

    scores = cross_val_score(model, X, y, cv=5)
    return scores.mean()


def init_population(size):
    population = []
    for _ in range(size):
        individual = [
            random.randint(10, 200),   # n_estimators
            random.randint(2, 20),     # max_depth
            random.randint(1, 10)      # min_samples_leaf
        ]
        population.append(individual)
    return population


def selection(population):
    population.sort(key=fitness, reverse=True)
    return population[:2]


def crossover(parent1, parent2):
    child = [
        (parent1[0] + parent2[0]) // 2,
        (parent1[1] + parent2[1]) // 2,
        (parent1[2] + parent2[2]) // 2
    ]
    return child


def mutation(individual, rate=0.3):
    if random.random() < rate:
        individual[0] += random.randint(-20, 20)
        individual[1] += random.randint(-3, 3)
        individual[2] += random.randint(-2, 2)

    individual[0] = max(10, min(200, individual[0]))
    individual[1] = max(2, min(20, individual[1]))
    individual[2] = max(1, min(10, individual[2]))

    return individual


def genetic_algorithm():
    population = init_population(8)
    generations = 25

    for gen in range(generations):
        parents = selection(population)
        child = crossover(parents[0], parents[1])
        child = mutation(child)

        population.sort(key=fitness)
        population[0] = child

        print(f"Generacija {gen+1} | Najbolji fitnes: {round(fitness(parents[0]), 4)}")

    best = selection(population)[0]
    return best, fitness(best)


best_solution, best_score = genetic_algorithm()

print("\nNajbolji pronađeni hiperparametri:")
print("Broj stabala:", best_solution[0])
print("Maksimalna dubina:", best_solution[1])
print("Min uzoraka u listu:", best_solution[2])
print("Najbolja tačnost:", round(best_score, 4))