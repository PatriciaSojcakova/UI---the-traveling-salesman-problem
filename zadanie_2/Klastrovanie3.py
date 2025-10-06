import math
import tkinter as tk
from random import randint

window = tk.Tk()
window.title("Klastrovanie")

canvas_width = 700
canvas_height = 700
canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="white")
canvas.pack()

# Inicializace proměnných
pole = [[0, 0, ""] for _ in range(40020)]
centroid = [[0, 0, ""] for _ in range(20)]

def Skalovanie(x, y):
    skala = canvas_width / 10000
    return (x + 5000) * skala, (y + 5000) * skala

def Platno2(array):
    #canvas.delete("all")  # Vymaže plátno před každým vykreslením
    for bod in array:
        x, y = Skalovanie(bod[0], bod[1])
        canvas.create_oval(x - 2, y - 2, x + 2, y + 2, fill=bod[2], outline="")

def Random(pocet):
    i = 0
    while i < pocet:
        x, y = randint(-5000, 5000), randint(-5000, 5000)
        f = '#fc0303'
        if (x, y) not in [(bod[0], bod[1]) for bod in pole]:  # Zabrání duplicitám
            pole[i][0], pole[i][1], pole[i][2] = x, y, f
            i += 1

def Next(p, pocet):
    for i in range(p, pocet):
        o = randint(0, i - 1)
        bod = pole[o]
        x, y = (
            randint(bod[0] - 10, bod[0] + 10),
            randint(bod[1] - 10, bod[1] + 10),
        ) if (bod[0] > 4900 or bod[0] < -4900 or bod[1] > 4900 or bod[1] < -4900) else (
            randint(bod[0] - 100, bod[0] + 100),
            randint(bod[1] - 100, bod[1] + 100),
        )
        pole[i][0], pole[i][1], pole[i][2] = x, y, '#fc0303'

def Iteracie():
    for i in pole:
        if i not in centroid:
            nejblizsi_centroid = min(centroid, key=lambda j: math.sqrt((i[0] - j[0]) ** 2 + (i[1] - j[1]) ** 2))
            i[2] = nejblizsi_centroid[2]

def Klastrovanie(k, p, s, iterace=0):
    global centroid
    if iterace == 0:  # Pouze při první iteraci
        for i in range(k):
            q = randint(0, s)
            centroid[i] = pole[q]
            centroid[i][2] = f'#{randint(0, 255):02x}{randint(0, 255):02x}{randint(0, 255):02x}'

    Iteracie()

    a = [0] * k  # Počítání pro dělení
    b = [[0, 0, centroid[i][2]] for i in range(k)]  # Suma pro nové centroidy
    for i in pole:
        for j in range(k):
            if i[2] == centroid[j][2]:
                a[j] += 1
                b[j][0] += i[0]
                b[j][1] += i[1]
                continue

    for i in range(k):
        if a[i] != 0:  # Dělení pouze pokud není nula
            b[i][0] //= a[i]
            b[i][1] //= a[i]

    if centroid == b:
        print("koniec")
        return

    centroid = b  # Aktualizace centroidů

    #Platno2(pole)  # Vykreslení po každé iteraci
    iterace += 1

    if iterace <= 100:  # Animace pro 3 iterace
        #window.after(1000, Klastrovanie, k, p, s, iterace)  # 1000 ms zpoždění
        print("iteracia", iterace)
        Klastrovanie(k, p, s,iterace)






# Spuštění algoritmu
Random(20)
Next(20, 40000)
Klastrovanie(20, 20, 40020)
Platno2(pole)  # Vykreslení po každé iteraci

window.mainloop()
