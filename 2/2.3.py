text = input("Put numbers here: ").split()
numbers = list(map(int, text))

total = sum(numbers)

average = total / len(numbers)

print(f"The total amount is {total}, the average number is {average}")
