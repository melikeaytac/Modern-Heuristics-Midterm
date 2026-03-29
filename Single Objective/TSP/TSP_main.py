from TSP_Iterated_Hill_Climber import *
from TSP_Simulated_Annealing import *
from TSP_GeneticAlgorithm import *

def testIteratedHillClimbing():
    print("Iterated Hill Climbing:")
    ihc = TSP_Iterated_Hill_Climber(100)
    ihc.run()
    print(ihc.get_best_solution())

def test2Opt():
    print("Solution and 2Opt Applied Solution:")
    s1 = TSP_Solution("random")
    print(s1)
    s2 = TSP_Neighborhood.two_opt_first(s1)
    print(s2)
    

def testSimulatedAnnealing():
    print("Simulated Annealing:")
    sa = TSP_Simulated_Annealing(100)
    sa.run()
    print(sa.getBestSolution())

def testGA():
    print("Genetic Algorithm:")
    popSize, nbOfGenerations = 100, 1000
    crossoverType, crossoverRate = "CX", 0.7
    mutationType, mutationRate = "swap", 0.03
    ga = TSP_GeneticAlgorithm(popSize, crossoverType, crossoverRate,
                              mutationType, mutationRate, nbOfGenerations)
    ga.run()
    print(ga.getBestSolution())

instanceName = "./problem_instances_TSP/berlin52.tsp"
TSP_Problem_Instance(instanceName)
#testIteratedHillClimbing()
#testSimulatedAnnealing()
testGA()

