import math
import numpy as np
from numpy.ma.core import arctan


def small_distance(lat1, lon1, lat2, lon2):
    R = 20925600  # feet

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1
    mean_lat = (lat1 + lat2) / 2

    dx = R * math.cos(mean_lat) * dlon
    dy = R * dlat

    return abs(math.sqrt(dx * dx + dy * dy))


def computeDistanceCoords(fileName):
    file = open(fileName)
    next(file)
    line1 = file.readline().strip().split(",")
    lat1 = float(line1[0])
    lat2 = float(line1[1])
    total = 0
    distanceCoordinates = [[0, float(line1[2]) * 3.28]]

    for line in file:
        lineSplit = line.strip().split(",")
        distance = small_distance(lat1, lat2, float(lineSplit[0]), float(lineSplit[1]))

        total += distance
        distanceCoordinates.append([distanceCoordinates[-1][0] + distance, float(lineSplit[2]) * 3.28])

        lat1 = float(lineSplit[0])
        lat2 = float(lineSplit[1])
    return distanceCoordinates

def computeElevationGain(distanceCoords):
    elevationGain = 0
    for i in range(len(distanceCoords) - 1):
        if distanceCoords[i + 1][1] > distanceCoords[i][1]:
            elevationGain += distanceCoords[i + 1][1] - distanceCoords[i][1] - 1
    return elevationGain

def computeSteepestHalfMile(distanceCoords):
    steepestBitRise = 0
    steepestBitRun = 0
    for i in range(len(distanceCoords) - 25):
        if (distanceCoords[i + 25][1] - distanceCoords[i][1] > steepestBitRise):
            steepestBitRise = distanceCoords[i + 25][1] - distanceCoords[i][1]
            steepestBitRun = distanceCoords[i + 25][0] - distanceCoords[i][0]
    return arctan(steepestBitRise / steepestBitRun) * 100
