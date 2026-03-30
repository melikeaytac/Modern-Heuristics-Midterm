from statistics import mean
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

def run_single_ga(popSize=100, nbOfGenerations=1000, crossoverType="CX", crossoverRate=0.7, mutationType="swap", mutationRate=0.3):
    ga = TSP_GeneticAlgorithm(popSize, crossoverType, crossoverRate, mutationType, mutationRate, nbOfGenerations)
    ga.run()
    return ga.getBestSolution()

def run_experiments():
    configs = []
    option = 1
    for crossoverType in ["PMX", "CX"]:
        for mutationType in ["swap", "insert"]:
            for popSize in [100, 1000]:
                for iteration in [100, 1000]:
                    configs.append((option, crossoverType, mutationType, popSize, iteration))
                    option += 1

    overall_best_solution = None

    for option, crossoverType, mutationType, popSize, iteration in configs:
        run_bests = []
        best_solution_this_option = None

        for _ in range(10):
            best_solution = run_single_ga(
                popSize=popSize,
                nbOfGenerations=iteration,
                crossoverType=crossoverType,
                crossoverRate=0.7,
                mutationType=mutationType,
                mutationRate=0.3,
            )
            run_bests.append(best_solution.getFitness())

            if best_solution_this_option is None or best_solution.getFitness() < best_solution_this_option.getFitness():
                best_solution_this_option = copy(best_solution)

            if overall_best_solution is None or best_solution.getFitness() < overall_best_solution.getFitness():
                overall_best_solution = copy(best_solution)

        print(
            f"Option {option}: ct={crossoverType}, mt={mutationType}, popSize={popSize}, iteration={iteration}, "
            f"Best Fitness={min(run_bests):.2f}, Average of Bests={mean(run_bests):.2f}"
        )

    print(f"\nOverall Best Fitness: {overall_best_solution.getFitness():.2f}")
    print(f"Overall Best Tour: {overall_best_solution.getTour()}")

instanceName = "./problem_instances_TSP/berlin52.tsp"
TSP_Problem_Instance(instanceName)

if __name__ == "__main__":
    run_experiments()
