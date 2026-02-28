# Function to calculate area and perimeter of rectangle
def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter


# Power function
def power(base, exp):
    return base ** exp


# Average function
def average(numbers_list):
    return sum(numbers_list) / len(numbers_list)


# ---- Main Program ----

# Rectangle calculation
length = float(input("Enter length: "))
width = float(input("Enter width: "))

area, perimeter = calc_rectangle(length, width)
print(f"Area: {area}, Perimeter: {perimeter}")

# Power calculation
result_power = power(2, 10)
print("2^10 =", result_power)

# Average calculation
numbers = [10, 20, 30, 40]
result_average = average(numbers)
print("Average =", result_average)