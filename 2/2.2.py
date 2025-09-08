text = input("Put numbers here: ").split()
numbers = list(map(int, text))

target = int(input("Put the target number: "))

count = numbers.count(target)

print(f"The number {target} appears in the list {count} times.")