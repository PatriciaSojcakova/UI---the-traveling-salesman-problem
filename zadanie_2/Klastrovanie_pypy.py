import copy
import math
import tkinter as tk
from json.encoder import INFINITY
from random import randint


#TODO: spustaj s pypy


window = tk.Tk()
window.title("Klastrovanie")

canvas_width = 700
canvas_height = 700

canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="white")
canvas.pack()

all = [[0, 0, ""] for _ in range(40020)]


def Skalovanie(x, y):
    skala = canvas_width / 10000
    a, b = (x + 5000) * skala, (y + 5000) * skala
    return a, b

def Platno(pole):
    for i in range(len(pole)):
        x, y = Skalovanie(pole[i][0], pole[i][1])
        canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill=pole[i][2], outline="")

def Random(pocet):
    i = 0
    while i < pocet:
        x, y = randint(-5000, 5000), randint(-5000, 5000)
        f = '#fc0303'
        if (x, y) not in all:
            all[i][0] = x
            all[i][1] = y
            all[i][2] = f
            i += 1

def Next(prve, pocet):
    for i in range(prve, pocet):
        r = randint(0, i - 1)
        bod = all[r]
        if (bod[0] > 4900) or (bod[0] < -4900) or (bod[1] > 4900) or (bod[1] < -4900):
            x, y = bod[0] + randint(-20,20), bod[1] + randint(-20,20)
        else:
            x, y = bod[0] + randint(-100,100), bod[1] + randint(-100,100)
        f = f'#fc0303'

        all[i][0] = x
        all[i][1] = y
        all[i][2] = f

def Iteracie(oid, pole):
    for i in pole:
        if i not in oid:
            suma = INFINITY
            for j in oid:
                q = math.sqrt((i[0] - j[0]) ** 2 + (i[1] - j[1]) ** 2)
                if q < suma:
                    suma = q
                    i[2] = j[2]
    return pole

def Vyhodnotenie(k, oid, pole):
    suma = [0] * k
    d = [0] * k
    for i in pole:
        if i not in oid:
            for j in range(len(oid)):
                if i[2] == oid[j][2]:
                    q = math.sqrt((i[0] - oid[j][0]) ** 2 + (i[1] - oid[j][1]) ** 2)
                    suma[j] += q
                    d[j] += 1

    for i in range(len(suma)):
        if d != 0:
            suma[i] /= d[i]

    p = 0

    for i in range(len(suma)):
        if suma[i] > 500:
            p += 1

    print(f"Zhlukovač je úspešný na: {100 - (p * 100) / k}%")

def Centroid(k, centroid, pole):
    d = [0] * k
    suma = [[0, 0, ""] for _ in range(k)]
    for i in pole:
        for j in range(len(centroid)):
            if i[2] == centroid[j][2]:
                d[j] += 1
                suma[j][0] += i[0]
                suma[j][1] += i[1]
                suma[j][2] = i[2]
                continue

    for i in range(k):
        if d[i] != 0:
            suma[i][0] //= d[i]
            suma[i][1] //= d[i]

    return suma

def Medoid(k, medoid, pole):
    a = [[] for _ in range(k)]                  # utriedenie pola
    med = [[0, 0, ""] for _ in range(k)]        # medoid

    for i in pole:
        for j in range(len(medoid)):
            if i[2] == medoid[j][2]:
                a[j].append(copy.deepcopy(i))
                break

    for i in range(len(a)):
        q = INFINITY
        bod = None
        for j in a[i]:
            suma = 0
            for k in a[i]:
                if j != k:
                    suma += math.sqrt((j[0] - k[0]) ** 2 + (j[1] - k[1]) ** 2)

            suma /= len(a[i])
            if suma < q:
                q = suma
                bod = j
        med[i] = bod

    return med

def Klastrovanie(k, s, o, pole, x):
    oid = [[0, 0, ""] for _ in range(k)]        #centroid / medoid
    for i in range(k):
        q = randint(0, s-1)
        oid[i] = pole[q]

        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)
        oid[i][2] = f'#{r:02x}{g:02x}{b:02x}'

    akt = None
    for y in range(100):
        pole = Iteracie(oid, pole)

        if o == 'c':
            akt = Centroid(k, oid, pole)
        elif o == 'm':
            akt = Medoid(k, oid, pole)

        if akt == oid:
            if x == 0:
                Vyhodnotenie(k, oid, pole)
                return pole
            else:
                return akt

        oid = akt

def Variabilita(centroid, c, pole):
    arr = [0]*c
    a = [0]*c
    for i in pole:
        for j in range(len(centroid)):
            if i[2] == centroid[j][2]:
                arr[j] += math.sqrt( (i[0] - centroid[j][0]) ** 2 + (i[1] - centroid[j][1]) ** 2 )
                a[j] += 1

    for i in range(len(arr)):
        arr[i] //= a[i]

    return arr

def Zhlukovanie(pole):
    #vyber centroidu
    c = [0,0,""]            #novy centroid
    for i in pole:
        c[0] += i[0]
        c[1] += i[1]
    c[0] //= len(pole)
    c[1] //= len(pole)
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    c[2] = f'#{r:02x}{g:02x}{b:02x}'

    cent = [[]]
    cent[0] = copy.deepcopy(c)

    # priradenie bodov k centroidu
    pole = Iteracie(cent, pole)

    r = False
    while r == False :
        r = True

        #vypocet vnutornej variability
        var = Variabilita(cent, len(cent), pole)

        y = -1
        for i in range(len(var)):
            y += 1
            if var[i] > 500:
                #tu sa robia 2 nove centroidy
                nove_pole = []
                for j in pole:
                    if j[2] == cent[y][2]:
                        nove_pole.append(copy.deepcopy(j))
                nove_cent = Klastrovanie(2,len(nove_pole),"c",nove_pole,1)

                cent.pop(y)
                cent[y:y] = copy.deepcopy(nove_cent)

                y += 1
                r = False

        # priradenie bodov k centroidu
        pole = Iteracie(cent, pole)

    print("Divizne zhlukovanie bolo uspesne.")


Random(20)
Next(20, 40000)

w = input("K-means s centroidom - c\nK-means s medoidom - m\nDivizne zhlukovanie - d:")
if w == 'd':
    Zhlukovanie(all)
else:
    all = Klastrovanie(20, len(all), w, all, 0)

Platno(all)
window.mainloop()