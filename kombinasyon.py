import tkinter as tk
import random

renkler = ["kırmızı", "yeşil", "beyaz", "sarı"]
tk_renk = {
    "kırmızı": "red",
    "yeşil": "green",
    "beyaz": "white",
    "sarı": "yellow",
    "boş": "gray80"
}

def yeni_kombinasyon():
    # 4 rengi 1 kere kullan + 2 adet boş
    liste = renkler + ["boş", "boş"]
    random.shuffle(liste)

    # Etiketlere uygula
    for i in range(6):
        kareler[i].config(bg=tk_renk[liste[i]])

# Pencere
pencere = tk.Tk()
pencere.title("6 Boşluk Rastgele Kombinasyon")

# 6 kare
kareler = []
for i in range(6):
    kare = tk.Label(pencere, width=10, height=5, bg="gray80", relief="ridge")
    kare.grid(row=0, column=i, padx=5, pady=10)
    kareler.append(kare)

# Buton
buton = tk.Button(pencere, text="Yeni Kombinasyon", command=yeni_kombinasyon)
buton.grid(row=1, column=0, columnspan=6, pady=10)


if __name__ == "__main__":
    yeni_kombinasyon() # Pencere açılınca hemen bir kombinasyon gösterir
    pencere.mainloop()
