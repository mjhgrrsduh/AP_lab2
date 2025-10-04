a = input()
b = input()
c = input()

rez1 = ""
for i in a:
    if int(i) % 2 == 0:
        rez1 = rez1 + "*"
    else:
        rez1 = rez1 + i

rez2 = ""
for i in b:
    if int(i) % 2 == 0:
        rez2 = rez2 + "*"
    else:
        rez2 = rez2 + i

rez3 = ""
for i in c:
    if int(i) % 2 == 0:
        rez3 = rez3 + "*"
    else:
        rez3 = rez3 + i

print(rez1)
print(rez2)
print(rez3)
