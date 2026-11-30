def text ():                 #ЗАДАЧА 1
    print ('''"Don't compare yourself with anyone in this world…
if you do so, you are insulting yourself."''', "\n                                          Bill Gates")
text ()

def chet (perv, vtor):      #ЗАДАЧА 2
    if perv > vtor:
        perv, vtor = vtor, perv
    for chis in range (perv, vtor + 1):
        if chis % 2 == 0:
            print (chis)
perv = int (input ("Введите первое число: "))
vtor = int (input ("Введите второе число: "))
chet (perv, vtor)

def kvadrat (odna, simvol, zapol):    #ЗАДАЧА 3
    for stroc in range (odna):
        for stolbec in range (odna):
            if zapol or stroc == 0 or stroc == odna - 1 or stolbec == 0 or stolbec == odna - 1:
                print (simvol, end="")
            else:
                print (" ", end="")
        print ()
odna = int (input ("Введите длину: "))
simvol = input ("Введите символ: ")
zapol = input ("Заполненный квадрат? да или нет: ") == "да"
kvadrat (odna, simvol, zapol)

def minimum (i, o, y, g, l):  #ЗАДАЧА 4
    return min (i, o, y, g, l)


i = int (input ("Введите первое число: "))
o = int (input ("Введите второе число: "))
y = int (input ("Введите третье число: "))
g = int (input ("Введите четвёртое число: "))
l = int (input ("Введите пятое число: "))
print (minimum (i, o, y, g, l))

def proiz (a, b):          #ЗАДАЧА 5
    if a > b:
        a, b = b, a
    c = 1
    for chis in range (a, b + 1):
        c *= chis
    return c
a = int (input ("Введите начало диапазона: "))
b = int (input ("Введите конец диапазона: "))
print (proiz (a, b))

def kolvo (chislo): #ЗАДАЧА 6
    return len (str (abs (chislo)))
chislo = int (input ("Введите число: "))
print (kolvo (chislo))

def palin (c1): #ЗАДАЧА 7
    s2 = str (c1)
    return s2 == s2[::-1]
c1 = int (input ("Введите число: "))
print (palin (c1))
