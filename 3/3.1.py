import random 

n = 10 
numbers = [random.randint(-5, 10) for i in range(n)]
print(f"The list: {numbers}")

1.
negative = 0 
for num in numbers:
    if num < 0:
        negative += num

2.
even = sum(num 
for num in numbers 
    if num % 2 == 0)

3.
odd = sum(num 
for num in numbers 
    if num % 2 != 0)

4.
index_3 = 1
for i in range(len(numbers)):
    if i % 3 == 0:
        index_3 *= numbers[i]

5.
min_val = min(numbers)
max_val = max(numbers)

min_index = numbers.index(min_val)
max_index = numbers.index(max_val)

start = min(min_index, max_index) + 1
end = max(min_index, max_index)

result = 1
for i in range(start, end):
    result *= numbers[i]

6.
min_val2 = min(numbers)
max_val2 = max(numbers)

min_index2 = numbers.index(min_val2)
max_index2 = numbers.index(max_val2)

start2 = min(min_index2, max_index2) + 1
end2 = max(min_index2, max_index2)

result2 = 0 
for i in range(start2, end2):
    result2 += numbers[i]

print(f"The negative is {negative}")
print(f"The even is {even}") 
print(f"The odd is {odd}")
print(f"The index of 3 is {index_3}")
print(f"The result of * is {result}")
print(f"The result of + is {result2}")