binary_string = input("Введіть рядок нулів та одиниць: ")
count = 0     
max_count = 0      
for char in binary_string:
    if char == '0':
        count += 1
        if count > max_count:
            max_count = count
    else:
        count = 0
print(max_count)