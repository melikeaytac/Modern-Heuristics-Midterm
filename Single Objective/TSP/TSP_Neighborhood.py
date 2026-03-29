from TSP_Solution import *

class TSP_Neighborhood:

    @staticmethod
    def swap_search(s):

        best_neighbor = deepcopy(s)

        n = len(s.getTour())

        for i in range(n - 1):
            for j in range(i + 1, n):
                neighbor = deepcopy(s)
                neighbor.swap(i, j)

                if neighbor.getFitness() < best_neighbor.getFitness():
                    best_neighbor = deepcopy(neighbor)

        return best_neighbor

    @staticmethod
    def two_opt_first(s):
        
        sn = copy(s)
        n = len(sn.getTour())

        modified = True

        while modified:
            modified = False

            for i in range(n - 2):
                for j in range(i + 2, n - 1):

                    d_i_j = TSP_Problem_Instance.getDistance(sn.getCity(i), sn.getCity(j))
                    d_i1_j1 = TSP_Problem_Instance.getDistance(sn.getCity(i + 1), sn.getCity(j + 1))
                    d_i_i1 = TSP_Problem_Instance.getDistance(sn.getCity(i), sn.getCity(i + 1))
                    d_j_j1 = TSP_Problem_Instance.getDistance(sn.getCity(j), sn.getCity(j + 1))

                    if d_i_j + d_i1_j1 < d_i_i1 + d_j_j1:
                        sn.reverse(i + 1, j)
                        modified = True
                        break

                if modified:
                    break

        return sn