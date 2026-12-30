from pathlib import Path

from numpy.ma.core import arctan

from trail_operations import computeDistanceCoords, computeElevationGain, computeSteepestHalfMile

class Trail:
    def __init__(self, filepath):
        self.__filepath = filepath
        self.__name = filepath.stem
        self.__distanceCoords = computeDistanceCoords(filepath)
        self.__distance = self.__distanceCoords[-1][0] / 5280
        self.__elevationGain = computeElevationGain(self.__distanceCoords)
        self.__averageSteepness = arctan(self.__elevationGain / (self.__distance * 5280)) * 200
        self.__steepestHalfMile = computeSteepestHalfMile(self.__distanceCoords)


        # print(self.__name)
        # print(f"{self.__distance:.2f} miles")
        # print(f"{self.__elevationGain:.0f} feet")
        # print(f"{self.__averageSteepness:.2f}%")
        # print(f"{self.__steepestHalfMile:.2f}%")
        # print()
    def __str__(self):
        sb = (f"{self.__name}\n"
              f"{self.__distance:.2f} miles\n"
              f"{self.__elevationGain:.0f} feet\n"
              f"{self.__averageSteepness:.2f}%\n"
              f"{self.__steepestHalfMile:.2f}%")
        return sb

    def getName(self):
        return self.__name

    def getDistance(self):
        return self.__distance

    def getElevationGain(self):
        return self.__elevationGain

    def getAvgSteepness(self):
        return self.__averageSteepness

    def getSteepestHalfMile(self):
        return self.__steepestHalfMile

    def getPath(self):
        return self.__filepath


