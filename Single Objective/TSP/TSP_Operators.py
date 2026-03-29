from random import randint, randrange
from copy import copy, deepcopy
from TSP_Solution import *

class TSP_Operators:

    # CROSSOVERS
    @classmethod
    def crossover(cls, crossoverType, P1 : list, P2 : list) -> list:
        # n : number of times to apply the mutation move (swap or insert)
        # 10% of the tour length
        if crossoverType == "CX":
            return TSP_Operators._CX(P1,P2)
        elif crossoverType == "PMX":
            return TSP_Operators._PMX(P1,P2)
        

    @classmethod
    def _CX(cls, P1 : list, P2 : list) -> list:
        size = len(P1)
        C1, C2 = [-1] * size, [-1] * size
        turn = True
        for ind in range(size):
            if not (C1[ind] == -1):
                continue
            cycle = list()
            current = ind
            while not (P2[current] == P1[ind]):
                cycle.append(current)
                current = P1.index(P2[current])
            cycle.append(current)
            
            # Filling the offspring
            for i in cycle:
                if turn:
                    C1[i] = P1[i]
                    C2[i] = P2[i]
                else:
                    C1[i] = P2[i]
                    C2[i] = P1[i]
            turn = not turn
        
        return C1, C2
    
    
    @classmethod
    def _PMX(cls, P1 : list, P2 : list) -> list:
        # YOU DEFINE THE FUNCTION
        pass
    
    
    # MUTATIONS
    @classmethod
    def mutate(cls, mutationType, P : TSP_Solution) -> None:
        # n : number of times to apply the mutation move (swap or insert)
        # 10% of the tour length

        if mutationType == "swap":
            TSP_Operators._swap(P)
        elif mutationType == "insert":
            TSP_Operators._insert(P)
    
    @classmethod
    def _swap(cls, C : TSP_Solution) -> None:
        n = C.getTourSize() // 10 + 1
        for i in range(n):
            index1, index2 = randrange(n), randrange(n)
            C.swap(index1,index2)
    
    @classmethod
    def _insert(cls, C : TSP_Solution) -> None:
        n = C.getTourSize() // 10 + 1
        for i in range(n):
            index1, index2 = randrange(n), randrange(n)
            C.insert(index1,index2)
    