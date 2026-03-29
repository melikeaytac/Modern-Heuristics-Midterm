class TSP_Problem_Instance:
    
    __n = 0  # Class-level variable
    __DM = list()
         
    def __init__(self, instanceName):
        self.instanceName = instanceName
        self.__readFromFile()
        self.__calculateDM()
    
    def __readFromFile(self):
        try:
            instanceFile = open(self.instanceName)
            lines = instanceFile.readlines()
            self.__coord = list()
            for singleLine in lines:
                if singleLine[0].isnumeric():
                    self.__coord.append([float(singleLine.split()[1]),
                                       float(singleLine.split()[2])])
            TSP_Problem_Instance.__n = len(self.__coord)  # Update class-level variable
            instanceFile.close()
        except:
            print("File error")
            
    def __calculateDM(self):
        TSP_Problem_Instance.__DM = list()
        
        for i in range(len(self.__coord)):
            row = []
            for j in range(len(self.__coord)):
                if i == j:
                    distance = 0
                else:
                    distance = ((self.__coord[i][0]-self.__coord[j][0])**2
                              + (self.__coord[i][1]-self.__coord[j][1])**2) ** 0.5
                row.append(distance)
            TSP_Problem_Instance.__DM.append(row)
        
            
    @classmethod
    def getNbOfCities(cls):  # Use cls instead of self
        return cls.__n
    
    @classmethod
    def getDistance(cls, city1, city2):
        return cls.__DM[city1][city2]
