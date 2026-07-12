import random
import statistics

numbers = [random.randint(100, 150) for _ in range(100)]

print("Random numbers :")
print(numbers)

mean = statistics.mean(numbers)
median = statistics.median(numbers)
mode = statistics.mode(numbers)

print("Mean =", mean)
print("Median =", median)
print("Mode =", mode)