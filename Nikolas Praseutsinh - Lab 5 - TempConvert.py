"""
Nikolas Praseutsinh
Python Programming 2026
Due: November 19, 2026
Lab 5: Temperature Conversion
"""

#Function to convert fahrenheit to celsius
def tempConvert():
    with open("tempConv.txt", "w") as outFile:

        #Write the headings to the file
        outFile.write("Fahrenheit   Celsius\n")

        #Goes through each temperature from -300 to 212
        for fahrenheit in range(-300, 213):

            #Calculate celsius
            celsius = (fahrenheit - 32) * 5 / 9

            #Convert the temperatures to strings
            f = str(fahrenheit) + ".000"
            c = str(round(celsius, 3))

            #Add zeros if celsius has less than 3 decimal places
            while len(c.split(".")[1]) < 3:
                c += "0"

            #Add spaces until both columns are 10 characters wide
            while len(f) < 10:
                f = " " + f

            while len(c) < 10:
                c = " " + c

            #Write both temperatures to the file
            outFile.write(f + c + "\n")


tempConvert()
