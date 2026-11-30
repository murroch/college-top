a = int (input ("Введите x: "))          #ЗАДАЧА 1
b = int (input ("Введите степень y: "))
c = 1
if a == 0 and b < 0:
    print ("ноль не возводится в отрицательную степень")
else:
    for i in range (abs (b)):
        c *= a
    if b < 0:
        c = 1 / c
    print (c)
    
kolv = 0                            #ЗАДАЧА 2
for a1 in range (100, 1000):
    b2 = str (a1)
    for c3 in b2:
        if b2.count (c3) == 2:
            kolv += 1
            break
print ("Итог:", kolv)

kolv1 = 0                           #ЗАДАЧА 3
for a2 in range (100, 10000):            
    b2 = str (a2)
    c2 = True
    for d2 in b2:
        if b2.count (d2) > 1:
            c2 = False
            break
    if c2:
        kolv1 += 1
print ("Итог:", kolv1)

chis = int (input ("Введите целое число: "))   #ЗАДАЧА 4
rez = ""
for cif in str (abs (chis)):
    if cif != "3" and cif != "6":
        rez += cif
if rez == "":
    rez = "0"
rez = int (rez)
if chis < 0:
    rez = -rez
print ("Итог:", rez)
