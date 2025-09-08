text = input("Put your text: ")

text2 = ".  ".join(s.capitalize() for s in text.split(". "))

count = sum(
    char.isdigit()
    for char in text
)

signs_count = sum(
    char in '.,!?;:""*+=-_'
    for char in text
)

exclam_count = text.count('!')

print(f"The new text is {text2}. The amount of digits is {count}. The amount of signs is {signs_count}. The amount of exclamation is {exclam_count}.")