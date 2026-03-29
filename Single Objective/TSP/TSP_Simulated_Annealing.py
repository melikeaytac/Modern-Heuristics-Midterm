from TSP_Neighborhood import *
import math

class TSP_Simulated_Annealing:
    
    _minT = 0.1
    
    def __init__(self, T):
        self._T = T
        
    def run(self):
        sc = TSP_Solution()
        self._bestSolution = deepcopy(sc)
        while (self._T > self._minT):
            local = False
            while not local:
                sn = deepcopy(sc)
                a = randint(0,TSP_Problem_Instance.getNbOfCities() - 1)
                b = randint(0,TSP_Problem_Instance.getNbOfCities() - 1)
                sn.swap(a,b)
                
                if sn.getFitness() < sc.getFitness():
                    sc = deepcopy(sn)
                    if sn.getFitness() < self._bestSolution.getFitness():
                        self._bestSolution = copy(sn)
                        local = True
                else:
                    delta = math.exp(-abs(sn.getFitness() - sc.getFitness()) / self._T)
                    if random() < delta:
                        sc = deepcopy(sn)
            self._T *= 0.9;
    
    def getBestSolution(self):
        return self._bestSolution