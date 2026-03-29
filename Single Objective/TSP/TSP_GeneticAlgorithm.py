from TSP_Population import *
from TSP_Operators import *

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
        # Initializing a random population.
        # Evaluations of the solutions are done in constructing the solution
        population = TSP_Population(self.__popSize)

        # Finding the best solution in the population
        self.__best = population.findBestSolution()
        
        #print("Generation: 0...", sep="",end="")
        # Generational iterations
        for i in range(self.__nbOfGenerations):
            
            #print(i+1,"...",sep="",end="")
            
            # Beginning each generation with an empty child population
            offspring = TSP_Population(0)

            # This loop is for the generating the offspring
            # By the end of the generational loop:
            # 0 <= offspring.getPopulationSize() <= popSize 
            for j in range(self.__popSize // 2):
            
                # Selecting two parents by binary tournament
                p1 = population.tournamentSelection(2)
                p2 = population.tournamentSelection(2)
                
                applied = False
                
                # Crossover
                c1, c2 = copy(p1), copy(p2)
                if random() < self.__crossoverRate:
                    c1Tour, c2Tour = TSP_Operators.crossover(self.__crossoverType,
                                                             c1.getTour(),
                                                             c2.getTour())
                    c1 = TSP_Solution(c1Tour)
                    c2 = TSP_Solution(c2Tour)
                
                # Mutation
                if random() < self.__mutationRate:
                    c1Tour = TSP_Operators.mutate(self.__mutationType,c1)
                    c2Tour = TSP_Operators.mutate(self.__mutationType,c2)
                    c1 = TSP_Solution(c1Tour)
                    c2 = TSP_Solution(c2Tour)
                
                # Update the best solution
                self.__updateBest(c1)
                self.__updateBest(c2)
                
                # Filling the offspring population
                offspring.addSolution(c1)
                offspring.addSolution(c2)

            # Combining the parent and offspring populations
            population.extendPopulation(offspring)

            # Survival selection before next generational iteration.
            population.survivalSelection()
        #print()


    def getBestSolution(self):
        return self.__best
    
    def __updateBest(self, solution : TSP_Solution):
        if (solution is not None) and (solution.getFitness() < self.__best.getFitness()):
            self.__best = copy(solution)
            #print(self.__best)