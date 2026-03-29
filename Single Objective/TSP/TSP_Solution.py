from TSP_Problem_Instance import *
from random import shuffle, randrange, random, seed, randint
from copy import copy, deepcopy

class TSP_Solution:
    
    def __init__(self, initType = "random"):
        self.__reset()
        if isinstance(initType, list):
            self.__constructByTour(initType)    
        elif initType == "ordered":
            self.__constructOrdered()
        else:
            self.__constructRandom()
        self._evaluate()
        
    
    def __reset(self):
        self.__tour = list()
        
    def __constructByTour(self, initType):
        self.__tour = copy(initType)
        
    
    def __constructOrdered(self):
        for i in range(TSP_Problem_Instance.getNbOfCities()):
            self.__tour.append(i)
        
    def __constructRandom(self):
        for i in range(TSP_Problem_Instance.getNbOfCities()):
            self.__tour.append(i)
        shuffle(self.__tour)
    
    def _evaluate(self):
        self.__fitness = 0.0
        for i in range(len(self.__tour)-1):
            self.__fitness += TSP_Problem_Instance.getDistance(self.__tour[i],self.__tour[i+1])
        self.__fitness += TSP_Problem_Instance.getDistance(self.__tour[-1],self.__tour[0])
    
    def getTour(self):
        return self.__tour
    
    def getTourSize(self):
        return len(self.__tour)
    
    def getFitness(self):
        return self.__fitness
    
    def getPreviousCity(self,index):
        return self.__tour[index - 1]
    
    def getNextCity(self,index):
        return self.__tour[(index + 1) % len(self.__tour)]
    
    def getCity(self,index):
        return self.__tour[index]
    
    def setTour(self,tour):
        self.__tour = tour
        
    def setFitness(self,fitness):
        self.__fitness = fitness
    
    
    def _swapDelta(self, cityIndex1, cityIndex2):
        city1 = self.getCity(cityIndex1)
        city2 = self.getCity(cityIndex2)
        prevCity1 = self.getPreviousCity(cityIndex1)
        nextCity1 = self.getNextCity(cityIndex1)
        prevCity2 = self.getPreviousCity(cityIndex2)
        nextCity2 = self.getNextCity(cityIndex2)
        
        delta = TSP_Problem_Instance.getDistance(city1, prevCity1) + \
                TSP_Problem_Instance.getDistance(city1, nextCity1) + \
                TSP_Problem_Instance.getDistance(city2, prevCity2) + \
                TSP_Problem_Instance.getDistance(city2, nextCity2)
        
        return delta
    
    def swap(self,i,j):
        if i == j:
            return
        self.__fitness -= self._swapDelta(i, j);
        self.__tour[i], self.__tour[j] = self.__tour[j], self.__tour[i]
        self.__fitness += self._swapDelta(i, j);
    
    def insert(self,i,j):
        # YOU DEFINE THE FUNCTION
        # ADD A SPEED UP PROCESS
        pass
    
    def reverse(self, i, j):
        n = len(self.__tour)
        
        if i == j:
            return
        
        if i > j:
            i, j = j, i
                
        negativeSum = TSP_Problem_Instance.getDistance(self.getPreviousCity(i),self.getCity(i)) \
                      + TSP_Problem_Instance.getDistance(self.getCity(j),self.getNextCity(j))
        
        self.__tour[i:j+1] = self.__tour[i:j+1][::-1]
                
        positiveSum = TSP_Problem_Instance.getDistance(self.getPreviousCity(i),self.getCity(i)) \
                      + TSP_Problem_Instance.getDistance(self.getCity(j),self.getNextCity(j))
        
        self.__fitness += positiveSum - negativeSum
    
    def isValid(self):
        n = TSP_Problem_Instance.getNbOfCities()
        
        # Checking the tour size
        if not (len(self.__tour) == n):
            return "Tour Size Missmatch"
        
        # Checking the missing or repeating cities
        for i in range(n):
            if self.__tour.count(i) == 0 or self.__tour.count(i) > 1:
                return "Missing or Repeating Cities"
            
        # Checking the fitness
        if self.__fitness < 0:
            return "Problem with Fitness Value"
        
        return "Everything is Fine"
        
    
    def __str__(self):
        return "{0:.2f}; {1}; Valid:{2}".format(self.__fitness,self.__tour,self.isValid())