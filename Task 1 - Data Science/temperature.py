n = int(input("Enter number of days: "))
total = 0

for i in range(n):
    temp = float(input(f"Enter temperature for day {i+1}: "))
    total += temp

average = total / n
print("Average Temperature:", average)
