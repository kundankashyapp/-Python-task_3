'''
Write a python program that 
1 Asks the user for a number as input.
2. uses the math module to calculate the:
    square root of the number
    natural logarithm (log base) of the number
    sine of the number (in radians)
3 Displays  the calculated results
'''

import math

num = float(input("Enter a number: "))

Square_root = math.sqrt(num)
natural_log = math.log(num)
sine_value = math.sin(num)

print(f"Square root :{Square_root}")
print(f"Logarithm: {natural_log}")
print(f"Sine: {sine_value}")
