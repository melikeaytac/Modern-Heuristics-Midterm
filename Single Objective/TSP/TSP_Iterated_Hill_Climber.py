from TSP_Neighborhood import *

class TSP_Iterated_Hill_Climber:

    def __init__(self, max_iteration):
        self.max_iteration = max_iteration
        self.best = None

    def run(self):
        self.best = TSP_Solution()

        for t in range(self.max_iteration):

            local = False
            sc = TSP_Solution()

            while not local:
                best_neighbor = TSP_Neighborhood.swap_search(sc)

                if best_neighbor.getFitness() < sc.getFitness():
                    sc = copy(best_neighbor)
                    local = True

            if sc.getFitness() < self.best.getFitness():
                self.best = copy(sc)
                #print(f"{t}) {self.best.getFitness():.2f}")

    def get_best_solution(self):
        return self.best
