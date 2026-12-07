def slova ():                                          #ЗАДАЧА1
    print ("""“Don't let the noise of others' opinions
drown out your own inner voice.”""")
    print ("Steve Jobs".rjust (40))
slova ()
 
def chet (nachalo, konec):                            #ЗАДАЧА2
    if nachalo > konec:
        nachalo, konec = konec, nachalo
    for chislo in range (nachalo, konec + 1):
        if chislo % 2 == 0:
            print (chislo)
nachalo = int (input ("Введите первое число: "))
konec = int (input ("Введите второе число: "))
chet (nachalo, konec)

def risov(dlina, stor, sim):              #ЗАДАЧА3
    if stor == "горизонтальная":
        print(sim * dlina)
    elif stor == "вертикальная":
        for i in range(dlina):
            print(sim)
risov(5, "горизонтальная", "*")
risov(5, "вертикальная", "#")

def maximum (a, b, c, d, e):          #ЗАДАЧА4
    return max (a, b, c, d, e)
a = int (input ("Введите первое число: "))
b = int (input ("Введите второе число: "))
c = int (input ("Введите третье число: "))
d = int (input ("Введите четвёртое число: "))
e = int (input ("Введите пятое число: "))
print (maximum (a, b, c, d, e))

def summa(start, kon):              #ЗАДАЧА5
    total = 0
    for i in range(start, kon + 1):
        total += i
    return total
a = int(input("Введите начало диапазона: "))
b = int(input("Введите конец диапазона: "))
print("Сумма чисел:", summa(a, b))

def chis(number):                  #ЗАДАЧА6
    if number < 2:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True
n = int(input("Введите число: "))
print(chis(n))


def udacha(chislo):              #ЗАДАЧА7
    chislo = str(chislo)
    if len(chislo) != 6:
        return False
    perv = int(chislo[0]) + int(chislo[1]) + int(chislo[2])
    vtor = int(chislo[3]) + int(chislo[4]) + int(chislo[5])
    return perv == vtor
n = input("Введите шестизначное число: ")
print(udacha(n))
