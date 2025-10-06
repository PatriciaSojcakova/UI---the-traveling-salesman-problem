import tkinter as tk
from random import randint, choice

window = tk.Tk()
window.title("Klastrovanie")

canvas_width = 700
canvas_height = 700

canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="white")
canvas.pack()


pole = set()

def Skalovanie(x,y):
    skala = canvas_width/10000
    a,b = (x+5000) * skala, (y+5000) * skala
    return a,b

def Platno(x, y, f, n):
    x,y = Skalovanie(x,y)
    '''if n == 0:
        canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill=f)
    else:
        canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill=f, outline="", tags="kruh")
        canvas.tag_lower("kruh")'''
    canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill=f, outline="")

def Random(pocet):

    while len(pole) < pocet:
        x,y = randint(-5000,5000),randint(-5000,5000)
        '''r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)
        f = f'#{r:02x}{g:02x}{b:02x}'''
        f = '#fc0303'

        if(x,y) not in pole:
            pole.add((x,y,f))
            Platno(x,y,f,0)

    #print(pole)

def Next(p, pocet):

    while len(pole) < (p+pocet):
        bod = choice(list(pole))
        if (bod[0] > 4900) or (bod[0] < -4900) or (bod[1] > 4900) or (bod[1] < -4900):
            x, y = randint(bod[0] - 10, bod[0] + 10), randint(bod[1] - 10, bod[1] + 10)
        else:
            x, y = randint(bod[0] - 100, bod[0] + 100), randint(bod[1] - 100, bod[1] + 100)
        f = f'#fc0303'

        pole.add((x, y, f))
        Platno(x, y, f,1)




Random(20)
Next(20,40000)














"""Platno(10, 20, 30, 40)
Platno(50, 20, 70, 30)
Platno(25,58,78,59)"""

window.mainloop()