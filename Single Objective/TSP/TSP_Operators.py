from random import randrange
from TSP_Solution import TSP_Solution


class TSP_Operators:

    # =====================
    # CROSSOVERS
    # =====================
    @classmethod
    def crossover(cls, crossoverType, P1: list, P2: list):
        if crossoverType == "CX":
            return cls._CX(P1, P2)
        elif crossoverType == "PMX":
            return cls._PMX(P1, P2)
        else:
            raise ValueError(f"Unknown crossover type: {crossoverType}")

    @classmethod
    def _CX(cls, P1: list, P2: list):
        size = len(P1)
        C1, C2 = [-1] * size, [-1] * size
        visited = [False] * size

        for start in range(size):
            if visited[start]:
                continue

            index = start
            cycle = []

            while not visited[index]:
                visited[index] = True
                cycle.append(index)
                index = P1.index(P2[index])

            # cycle parity
            if len(cycle) % 2 == 0:
                for i in cycle:
                    C1[i] = P2[i]
                    C2[i] = P1[i]
            else:
                for i in cycle:
                    C1[i] = P1[i]
                    C2[i] = P2[i]

        return C1, C2

    @classmethod
    def _PMX(cls, P1: list, P2: list):
        size = len(P1)
        cut1, cut2 = sorted([randrange(size), randrange(size)])

        while cut1 == cut2:
            cut1, cut2 = sorted([randrange(size), randrange(size)])

        def pmx(parent1, parent2):
            child = [-1] * size

            # Copy segment
            child[cut1:cut2] = parent1[cut1:cut2]

            # Mapping
            for i in range(cut1, cut2):
                if parent2[i] not in child:
                    val = parent2[i]
                    pos = i
                    while True:
                        val2 = parent1[pos]
                        pos = parent2.index(val2)
                        if child[pos] == -1:
                            child[pos] = val
                            break

            # Fill remaining
            for i in range(size):
                if child[i] == -1:
                    child[i] = parent2[i]

            return child

        return pmx(P1, P2), pmx(P2, P1)

    # =====================
    # MUTATIONS
    # =====================
    @classmethod
    def mutate(cls, mutationType, solution: TSP_Solution) -> TSP_Solution:
        if mutationType == "swap":
            cls._swap(solution)
        elif mutationType == "insert":
            cls._insert(solution)
        else:
            raise ValueError(f"Unknown mutation type: {mutationType}")

        return solution

    @classmethod
    def _swap(cls, sol: TSP_Solution):
        size = sol.getTourSize()
        i, j = randrange(size), randrange(size)
        sol.swap(i, j)

    @classmethod
    def _insert(cls, sol: TSP_Solution):
        size = sol.getTourSize()
        i, j = randrange(size), randrange(size)
        sol.insert(i, j)