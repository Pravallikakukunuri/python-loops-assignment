import numpy as np

# task 1: Convert temperatures from Celsius to Fahrenheit
temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = (temps_celsius * 1.8) + 32
print("Temperatures in Celsius:", temps_celsius)
print("Temperatures in Fahrenheit:", temps_fahrenheit)
average_fahrenheit = np.mean(temps_fahrenheit)
print("Average Temperature in Fahrenheit:", average_fahrenheit)

#task 2
shape = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print("Shape of the array:", shape.shape)
print("total elements:", shape.size)
print("highest score:", shape.max())
print("lowest score:", shape.min())
print("range :", shape.max() - shape.min())

#task 3: Compare NumPy vs Python sum performance
import time

# Create NumPy array with numbers 1 to 50000
numpy_array = np.arange(1, 50001)

# Create Python list with numbers 1 to 50000
python_list = list(range(1, 50001))

# Measure NumPy sum time
time_start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
time_end_numpy = time.time()
numpy_time = time_end_numpy - time_start_numpy

# Measure Python sum time
time_start_python = time.time()
python_sum = sum(python_list)
time_end_python = time.time()
python_time = time_end_python - time_start_python

# Calculate speed difference
speed_multiplier = python_time / numpy_time

# Print results
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)
print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")
print(f"NumPy is {speed_multiplier:.1f}x faster")





