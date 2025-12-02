from tabulate import tabulate


def inches_to_cm(inches):
    return inches * 2.54


def cm_to_inches(cm):
    return cm / 2.54


measure = input(
    str.lower("What measuring are we converting from? \nCM, or INCH? "))

width = float(input("What is the width of the object? \n"))
length = float(input("What is the length of the object? \n "))
sleeve_length = float(input("What is the sleeve length of the object? \n"))
shoulder_width = float(input("What is the shoulder width of the object? \n"))
bottom_length = float(input("What is the bottom length of the object? \n"))

# conversion functions
if measure.upper() == "CM":
    total_width = (cm_to_inches(width))
    total_length = (cm_to_inches(length))
    total_sleeve_length = (cm_to_inches(sleeve_length))
    total_shoulder_width = (cm_to_inches(shoulder_width))
    total_bottom_length = (cm_to_inches(bottom_length))
elif measure.upper() == "INCH":
    total_width = (inches_to_cm(width))
    total_length = (inches_to_cm(length))
    total_sleeve_length = (inches_to_cm(sleeve_length))
    total_shoulder_width = (inches_to_cm(shoulder_width))
    total_bottom_length = (inches_to_cm(bottom_length))
else:
    print("Invalid measurement type. Please enter CM or INCH.")

# display results in table format:
print("Summary of Converted Measurements:")

if measure.upper() == "INCH":
    table_inch_to_cm = [
        ["Measurement Type", "Covnerted Value"],
        ["Width in cm", round(total_width)],
        ["Length in inches", round(total_length)],
        ["Sleeve Length in cm", round(total_sleeve_length)],
        ["Shoulder Width in cm", round(total_shoulder_width)],
        ["Bottom Length in cm", round(total_bottom_length)]]
    print(tabulate(table_inch_to_cm, headers="firstrow", tablefmt="fancy_grid"))
elif measure.upper() == "CM":
    table_cm_to_inches = [
        ["Measurement Type", "Covnerted Value"],
        ["Width in inches", round(total_width)],
        ["Length in inches", round(total_length)],
        ["Sleeve Length in inches", round(total_sleeve_length)],
        ["Shoulder Width in inches", round(total_shoulder_width)],
        ["Bottom Length in inches", round(total_bottom_length)]]
    print(tabulate(table_cm_to_inches, headers="firstrow", tablefmt="fancy_grid"))
else:
    print("Invalid measurement type. Please enter CM or INCH.")
