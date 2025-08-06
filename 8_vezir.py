import random
import tkinter as tk
form = tk.Tk()
form.geometry("2000x1000")
def calistir():
    y = 0
    while(y < 1):
        konumlar = []
        kisitli_yerler = []
        x = 0
        b = 1
        boyut = int(sayial.get("1.0", "end"))
        for i in range(1, boyut + 1):  
            for j in range(1, boyut + 1):  
                koordinat = (i, j)
                btn = tk.Button(form, text=f"{i},{j}", width=8, height=3, bg="gray", fg="white")
                btn.grid(row=i, column=j)
                butonlar[koordinat] = btn
        e = boyut
        while (b <= boyut + 1):
            while (x < 100):
                d = 0
                a = [b, random.randrange(1, boyut + 1)]
                for c in kisitli_yerler:
                    if(a == c):
                        d += 1
                        break
                if(d == 0):
                    konumlar.append(a)
                    kisitli_yerler.append(a)
                    for c in range(boyut):
                        kisitli_yerler.append([a[0] + e, a[1]])
                        e -= 1
                    for c in range(boyut):
                        kisitli_yerler.append([a[0] + e, a[1] + e])
                        kisitli_yerler.append([a[0] + e, a[1] - e])
                        e += 1
                    break
                x += 1
            b += 1
        if(len(konumlar) == boyut):
            y += 1    
            print(konumlar)
            for isim in konumlar:
                tup = tuple(isim)
                if tup in butonlar:
                    butonlar[tup].configure(bg="black")

calistirbutton = tk.Button(form, text = "çalıştır", width=16, height= 4, bg="black", fg="white", command = calistir)
calistirbutton.grid(padx=3, pady=3)
calistirbutton.place(x=1000, y=250)
sayial = tk.Text(form, width= 20, height=4)
sayial.grid(padx=4, pady=4)
sayial.place(x=1200, y=250)
butonlar = {}
form.mainloop()
