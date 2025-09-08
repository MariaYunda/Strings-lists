text = input("Put your text: ")

letters = 0
digits = 0

for i in text:
    if i.isalpha():
        letters += 1
    elif i.isdigit():
        digits += 1

print(f"the amount of letters is {letters}, the amount of digits is {digits}")