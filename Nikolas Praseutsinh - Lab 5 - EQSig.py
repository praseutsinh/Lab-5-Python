"""
Nikolas Praseutsinh
Python Programming 2026
Due: November 19, 2026
Lab 5: Earthquake Significance
"""

import json
import urllib.request
import math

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

#Find the amount of values in the list
count = len(sigList)

#Find the minimum and maximum values
minimum = min(sigList)
maximum = max(sigList)

#Calculate the mean
total = 0

for sig in sigList:
    total += sig

mean = total / count

#Find the middle of the list
middle = count // 2

#Checks if the amount of values is even or odd
if count % 2 == 0:
    median = (sigList[middle - 1] + sigList[middle]) / 2
else:
    median = sigList[middle]

#Calculate the standard deviation
total = 0

#Subtract the mean from each value and square it
for sig in sigList:
    difference = sig - mean
    total += difference ** 2

#Divide by the amount of values minus 1 and square root it
standardDeviation = math.sqrt(total / (count - 1))

#Create a dictionary to count each significance
countDict = {}

for sig in sigList:

    #Checks if the significance is already in the dictionary
    if sig in countDict:
        countDict[sig] += 1
    else:
        countDict[sig] = 1

#Find the highest count in the dictionary
maxCount = max(countDict.values())

#Function to round and add 3 decimal places
def decimalPlaces(number):
    text = str(round(float(number), 3))

    #Add zeros if there are less than 3 decimal places
    while len(text.split(".")[1]) < 3:
        text += "0"

    return text


#Print all the results
print("The minimum sig is", decimalPlaces(minimum))
print("The maximum sig is", decimalPlaces(maximum))
print("The mean sig is", decimalPlaces(mean))
print("The median sig is", decimalPlaces(median))
print("The standard deviation is", decimalPlaces(standardDeviation))

#Find and print the modes
for sig in countDict:
    if countDict[sig] == maxCount:
        print("The mode sig is", decimalPlaces(sig))
