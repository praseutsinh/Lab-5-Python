"""
Nikolas Praseutsinh
Python Programming 2026
Due: November 19, 2026
Lab 5: Uppercase
"""

#Function to convert text to uppercase
def toUppercase():

    #Open both text files
    with open("regular.txt", "r") as inFile:
        with open("uppercase.txt", "w") as outFile:

            #Goes through each line in the regular file
            for aLine in inFile:

                #Convert the line to uppercase
                text = aLine.upper()

                #Write the text to the new file
                outFile.write(text)


toUppercase()
