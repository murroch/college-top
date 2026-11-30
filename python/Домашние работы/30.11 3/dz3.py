def index (spisok):           #ЗАДАЧА 1
    return spisok.index (min (spisok))
spisok = list (map (int, input ("Введите числа через пробел: ").split ()))
print (index (spisok))

def sort (strochka):          #ЗАДАЧА 2
    chislo = strochka.split ()
    chislo.sort (key=float)
    return " ".join (chislo)
strochka = input ("Введите числа через пробел: ")
print (sort (strochka))