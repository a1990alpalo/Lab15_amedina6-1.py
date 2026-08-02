"""
Program: Lab 15 -Plot a Math Formula
Author: Alberto Medina
Purpose: Generate data from a mathematical formula and visualize it
using Matplolib. 
Starter code: No started code was used or referenced. This program was created from the assignment 
requirements. 
Date: August 1, 2026"""

import math 
import matplotlib.pyplot as plt 

x_vales = []
y_values = []

"""Generate points for the Lissajous curve from 0 to 720 degrees."""
for degree in range(0,721):
    #Convert the current degree value to radians.   
    t = math.radians(degree)

    #Calculate the x and y coordinates using the formulas.
    x_vales.append(math.sin(3 * t + math.pi / 2))
    y_values.append(math.sin(2 * t))

#Plot the calculated x and y coordinate lists. 
plt.plot(
    x_vales,
    y_values,
    color = "purple",
    linestyle = "-",
    linewidth =2,
)

#Add a descriptive title and labels to both axis. 
plt.title("Lissajous Curve")
plt.xlabel("X = sin(3t + pi/2)")
plt.ylabel("y = sin(2t)")

# Save the completed plot as a PNG image.
plt.savefig("lissajous_curve.png")

#Display the plot in a window
plt.show()