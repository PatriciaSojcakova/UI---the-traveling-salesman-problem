import copy
import math
import tkinter as tk
from copy import deepcopy
from json.encoder import INFINITY
from random import randint

window = tk.Tk()
window.title("Klastrovanie")

canvas_width = 700
canvas_height = 700

canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="white")
canvas.pack()


pole = [[0,0,""] for _ in range(40020)]
centroid = [[0,0,""] for _ in range(20)]

def Skalovanie(x,y):
    skala = canvas_width/10000
    a,b = (x+5000) * skala, (y+5000) * skala
    return a,b

def Platno(x, y, f):
    x,y = Skalovanie(x,y)
    canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill=f, outline="")

def Platno2(array):
    # canvas.delete("all")
    for i in range(len(array)):
        x, y = Skalovanie(array[i][0], array[i][1])
        canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill=array[i][2], outline="")

        '''if array[i] in centroid:
            canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill=array[i][2])
        else:
            canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill=array[i][2], outline="", tags="kruh")
            canvas.tag_lower("kruh")'''

def Random(pocet):
    i = 0
    while i < pocet:
        x,y = randint(-5000,5000),randint(-5000,5000)
        f = '#fc0303'
        if (x,y) not in pole:
            pole[i][0] = x
            pole[i][1] = y
            pole[i][2] = f
            #Platno(x,y,f)
            i += 1

def Next(p, pocet):
    for i in range(p, pocet):
        o = randint(0,i-1)
        bod = pole[o]
        if (bod[0] > 4900) or (bod[0] < -4900) or (bod[1] > 4900) or (bod[1] < -4900):
            x, y = randint(bod[0] - 10, bod[0] + 10), randint(bod[1] - 10, bod[1] + 10)
        else:
            x, y = randint(bod[0] - 100, bod[0] + 100), randint(bod[1] - 100, bod[1] + 100)
        f = f'#fc0303'

        pole[i][0] = x
        pole[i][1] = y
        pole[i][2] = f
        #Platno(x, y, f)

def Iteracie():
    #TODO: da sa zrychlit asi
    for i in pole:
        if i not in centroid:
            sum = INFINITY
            for j in centroid:
                q = math.sqrt((i[0] - j[0]) ** 2 + (i[1] - j[1]) ** 2)
                if q < sum:
                    sum = q
                    i[2] = j[2]

def Vyhodnotenie(k):
    sum = [0]*k
    de = [0]*k
    for i in pole:
        if i not in centroid:
            for j in range(len(centroid)):
                if i[2] == centroid[j][2]:
                    q = math.sqrt((i[0] - centroid[j][0]) ** 2 + (i[1] - centroid[j][1]) ** 2)
                    sum[j] += q
                    de[j] += 1

    for i in range(len(sum)):
        if de != 0:
            sum[i] /= de[i]

    p = 0
    """for i in range(k):
        print("Klaster",i+1)
        if sum[i] <= 500:
            print("dobre")
        else:
            print("zle")
            p += 1"""
    for i in range(len(sum)):
        if sum[i] > 500:
            p += 1


    print(f"Zhlukovač je úspešný na: {100-(p*100)/k}%")

def Centroid(k):
    a = [0] * k  # budem delit
    b = [[0, 0, ""] for _ in range(k)]  # suma
    for i in pole:
        for j in range(len(centroid)):
            if i[2] == centroid[j][2]:
                a[j] += 1
                b[j][0] += i[0]
                b[j][1] += i[1]
                b[j][2] = i[2]
                continue

    for i in range(k):
        if a[i] != 0:
            b[i][0] = b[i][0] // a[i]
            b[i][1] = b[i][1] // a[i]

    return b

def Medoid(k):
    #global pole
    #pole.sort(key=lambda x: x[-1])

    array =  [[]for _ in range(k)]              #utriedenie pola
    b = [[0, 0, ""] for _ in range(k)]          #medoid

    for i in pole:
        for j in range(len(centroid)):
            if i[2] == centroid[j][2]:
                array[j].append(copy.deepcopy(i))
                break


    for i in range(len(array)):             #ide 20x
        q = INFINITY
        bod = None
        for j in array[i]:
            sum = 0
            for k in array[i]:
                if j != k:
                    sum += math.sqrt( (j[0] - k[0] ) ** 2 + (j[1] - k[1]) ** 2 )

            sum /= len(array[i])
            if sum < q:
                q = sum
                bod = j
        print("Bod",i,":",bod)
        b[i] = bod

    return b






    '''b = [[0, 0, ""] for _ in range(k)]          # medoidy
    a = [INFINITY] * k                          # najlepsia cesta
    p = 0                                       # pozicia na ktoru sa bude zapisovat v poliach a,b
    f = pole[0][2]



    y = 0
    for i in range(len(pole)):
        print("pocitam medoidy",i)
        if pole[i][2] == f:
            z = y
            q = 0
            u = 0
            while pole[z][2] == f:
                q += math.sqrt( (pole[i][0] - pole[z][0])**2 + (pole[i][1] - pole[z][1])**2 )
                u += 1
                z += 1
            q /= u
            if q < a[p]:
                a[p] = q
                b[p] = pole[i]

        else:
            p += 1
            y = i
            f = pole[i][2]

            z = y
            q = 0
            u = 0
            while pole[z][2] == f:
                q += math.sqrt((pole[i][0] - pole[z][0]) ** 2 + (pole[i][1] - pole[z][1]) ** 2)
                u += 1
                z += 1
            q /= u
            if q < a[p]:
                a[p] = q
                b[p] = pole[i]

    print("koniec pocitania")
    return b'''

    '''b = [[0, 0, ""] for _ in range(k)]             #medoidy
    m = [INFINITY] * k     #najepsia cesta
    n = 0                                           #pozicia
    p = 0
    y = 0
    farba = pole[0][2]

    for i in pole:
        q = 0
        y = 0
        if farba == i[2]:
        
            while i[2] == pole[y][2]:
                y += 1
                q += math.sqrt((i[0] - pole[p][0]) ** 2 + (i[1] - pole[p][1]) ** 2)
                p += 1
            q /= p
            if q < m[n]:
                m[n] = q
                b[n] = i


        else:
            n += 1
            p = 0
            farba = i[2]'''

    '''a = [0] * k  #medoidy
    for i in pole:
        p = 0
        q = 0
        d = INFINITY
        for j in pole:
            if i == j:
                continue
            elif i[2] == j[2]:
                p += 1
                q += math.sqrt((i[0] - j[0]) ** 2 + (i[1] - j[1]) ** 2)
        q /= p'''








def Klastrovanie(k, s, o):
    global centroid
    for i in range(k):
        q = randint(0,s)
        centroid[i] = pole[q]

        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)
        centroid[i][2] = f'#{r:02x}{g:02x}{b:02x}'
        #Platno(centroid[i][0],centroid[i][1],centroid[i][2])

    #print(centroid)

    for y in range(10):
        #print("iteracia",y+1)
        Iteracie()

        #vypocet centroidu
        if o == 'c':
            b = Centroid(k)
        elif o == 'm':
            print("Medoidy",y)
            b = Medoid(k)

        if b == centroid:
            print("iteracia", y + 1)
            #print("koniec")
            return

        centroid = b





Random(20)
Next(20,40000)
Klastrovanie(20, 40020,'m')
Vyhodnotenie(20)
Platno2(pole)

"""Platno(10, 20, 30, 40)
Platno(50, 20, 70, 30)
Platno(25,58,78,59)"""

window.mainloop()