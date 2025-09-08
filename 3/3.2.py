import random 

n = 10 
numbers = [random.randint(-5, 10) for i in range(n)]
print(f"The list: {numbers}")

1.
even_list = []
for num in numbers:
    if num % 2 == 0:
        even_list.append(num)

2.
odd_list = []
for num in numbers:
    if num % 2 != 0:
        odd_list.append(num)

3.
negative_list = []
for num in numbers:
    if num < 0:
        negative_list.append(num)

4.
positive_list = []
for num in numbers:
    if num > 0:
        positive_list.append(num)


print(f"The even is {even_list}") 
print(f"The odd is {odd_list}")
print(f"The negative is {negative_list}")
print(f"The negative is {positive_list}")
