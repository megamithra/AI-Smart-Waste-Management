import random
import math

# Sample Smart Bin Locations
bins = {
    "Bin A": (2, 3),
    "Bin B": (5, 8),
    "Bin C": (1, 6),
    "Bin D": (7, 2),
    "Bin E": (9, 5)
}


def distance(a, b):
    x1, y1 = bins[a]
    x2, y2 = bins[b]
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)


def fitness(route):
    total = 0

    for i in range(len(route)-1):
        total += distance(route[i], route[i+1])

    return total


def crossover(parent1, parent2):

    start = random.randint(0, len(parent1)-2)
    end = random.randint(start+1, len(parent1)-1)

    child = [None]*len(parent1)

    child[start:end] = parent1[start:end]

    pointer = 0

    for city in parent2:

        if city not in child:

            while child[pointer] is not None:
                pointer += 1

            child[pointer] = city

    return child


def mutate(route):

    i = random.randint(0, len(route)-1)
    j = random.randint(0, len(route)-1)

    route[i], route[j] = route[j], route[i]

    return route


def get_best_route():

    population = []

    cities = list(bins.keys())

    # Initial Population
    for _ in range(30):
        route = cities[:]
        random.shuffle(route)
        population.append(route)

    # GA Iterations
    for _ in range(100):

        population = sorted(population, key=fitness)

        new_population = population[:10]

        while len(new_population) < 30:

            p1 = random.choice(population[:10])
            p2 = random.choice(population[:10])

            child = crossover(p1, p2)

            if random.random() < 0.2:
                child = mutate(child)

            new_population.append(child)

        population = new_population

    best = min(population, key=fitness)

    return best, round(fitness(best), 2)