from random import random
from TSP_Population import *
from TSP_Operators import *
from TSP_Solution import TSP_Solution


class TSP_GeneticAlgorithm:
    
    def __init__(self, popSize, crossoverType, crossoverRate,
                 mutationType, mutationRate, nbOfGenerations):
        self.__popSize = popSize
        self.__crossoverType = crossoverType
        self.__crossoverRate = crossoverRate
        self.__mutationType = mutationType
        self.__mutationRate = mutationRate
        self.__nbOfGenerations = nbOfGenerations
       
    def run(self):
        population = TSP_Population(self.__popSize)

        self.__best = population.findBestSolution()
        
        for i in range(self.__nbOfGenerations):
            
            offspring = TSP_Population(0)

            for j in range(self.__popSize // 2):
            
                # Selection
                p1 = population.tournamentSelection(2)
                p2 = population.tournamentSelection(2)
                
                # ⚡ deepcopy yerine hızlı copy
                c1 = TSP_Solution(p1.getTour().copy())
                c2 = TSP_Solution(p2.getTour().copy())
                
                # =====================
                # CROSSOVER
                # =====================
                if random() < self.__crossoverRate:
                    c1Tour, c2Tour = TSP_Operators.crossover(
                        self.__crossoverType,
                        c1.getTour(),
                        c2.getTour()
                    )
                    c1 = TSP_Solution(c1Tour)
                    c2 = TSP_Solution(c2Tour)
                
                # =====================
                # MUTATION
                # =====================
                if random() < self.__mutationRate:
                    c1 = TSP_Operators.mutate(self.__mutationType, c1)
                    c2 = TSP_Operators.mutate(self.__mutationType, c2)
                
                # Update best
                self.__updateBest(c1)
                self.__updateBest(c2)
                
                # Add to offspring
                offspring.addSolution(c1)
                offspring.addSolution(c2)

            population.extendPopulation(offspring)
            population.survivalSelection()


    def getBestSolution(self):
        return self.__best
    

    def __updateBest(self, solution: TSP_Solution):
        if (solution is not None) and (solution.getFitness() < self.__best.getFitness()):
            # ⚡ deepcopy yerine hızlı kopya
            self.__best = TSP_Solution(solution.getTour().copy())