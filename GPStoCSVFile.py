from trail import Trail
from pathlib import Path


def makeAttributeFile(filename):
    trailsCSV = list(Path("GPSCoords").iterdir())
    trailsAttributes = Path(filename)

    # write header (overwrite once)
    trailsAttributes.write_text("Name,Distance,Elevation Gain,Average Steepness,Steepest Half Mile\n")

    # append rows
    with open(trailsAttributes, "a") as f:
        for instance in trailsCSV:
            trail = Trail(instance)

            f.write(
                f"{trail.getName()},"
                f"{trail.getDistance():.2f},"
                f"{trail.getElevationGain():.0f},"
                f"{trail.getAvgSteepness():.2f},"
                f"{trail.getSteepestHalfMile():.2f}\n"
            )
    print("Made CSV File")