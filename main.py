

from CSVReader import csvReader
from GPStoCSVFile import makeAttributeFile
from menu import menu

from trail_operations import computeDistanceCoords
from trail import Trail





trails = csvReader("trails.csv")
print("Welcome to the Trail Sorter")

options1 = ["Filter Trails",
            "Sort Trails",
            "List All Trails",
            "Update Trail List"]
selection1 = menu(options1)

match selection1:
    case 0:
        filteredTrails = trails
        print("For any of the following filters, press enter without typing anything to skip a prompt")

        inputVal = input("Longer than (in miles):")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Distance") < float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Shorter than: ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Distance") > float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("More elevation than (in feet): ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Elevation Gain") < float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Less elevation than: ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Elevation Gain") > float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Average steepness greater than (in elevation grade): ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Average Steepness") < float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Average steepness less than: ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Average Steepness") > float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Stepest half mile steeper than: ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Steepest Half Mile") < float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = input("Steepest half mile less than: ")
        removeVals = []
        for key in range(len(trails)):
            if inputVal != "":
                if trails[key].get("Steepest Half Mile") > float(inputVal):
                    removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)

        inputVal = str(input("Trail name contains: ")).lower()
        removeVals = []
        for key in range(len(trails)):
            if inputVal not in trails[key].get("Name").lower():
                removeVals.append(trails[key])
        for val in removeVals:
            trails.remove(val)
        print()
        print("--------------------")
        for trail in trails:
            print(f"{trail.get("Name")}\n"
                  f"{trail.get("Distance")} Miles\n"
                  f"{trail.get("Elevation Gain")} Feet\n"
                  f"{trail.get("Average Steepness")}%\n"
                  f"{trail.get("Steepest Half Mile")}%\n")

        print(f"Number of trails: {len(trails)}")
        print("--------------------")
    case 1:
        print(1)
    case 2:
        print(2)
    case 3:
        makeAttributeFile("trails.csv")
        trails = csvReader("trails.csv")






