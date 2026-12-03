"""
Nikolas Praseutsinh
Python Programming 2026
Due: November 19, 2026
Lab 5: Earthquake Significance
"""

import json
import urllib.request
import statistics

#Function to create a list of earthquake significance
def makeSigList(earthquakeData):
    sigList = []
    earthquakes = earthquakeData.get('features')

    #Goes through each earthquake
    for i in range(len(earthquakes)):
        earthquake = earthquakes[i]
        properties = earthquake.get('properties')
        sig = properties.get('sig')

        #Add the significance to the list
        sigList.append(sig)

    return sigList


#Get the earthquake data from the website
handle = urllib.request.urlopen("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.geojson")

data = handle.read()
eData = json.loads(data)
handle.close()

#Create the list of significance values
sigList = makeSigList(eData)

#Sort the list from smallest to largest
sigList.sort()

#Print all the results
print(f"The minimum sig is {min(sigList):.3f}")
print(f"The maximum sig is {max(sigList):.3f}")
print(f"The mean sig is {statistics.mean(sigList):.3f}")
print(f"The median sig is {statistics.median(sigList):.3f}")
print(f"The standard deviation is {statistics.stdev(sigList):.3f}")

#Print the modes
for sig in statistics.multimode(sigList):
    print(f"The mode sig is {sig:.3f}")
