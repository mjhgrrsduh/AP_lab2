n = float(input("Введіть число: "))
a = int(n)             
b = int(round((n - a) * 100))  
if b == 0:
    new_number = a / 100.0 
elif b < 10:
    new_number = (b * 10) + (a / 100)  
else:
    new_number = b + a / 100.0
print("Нове число:", new_number)
