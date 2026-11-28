import urllib.request
import cv2
import matplotlib.pyplot as plt

url = "https://upload.wikimedia.org/wikipedia/commons/e/e3/Oranges_-_whole-halved-segment.jpg"

zapytanie = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(zapytanie) as odpowiedz, open("obrazek.jpg", "wb") as plik:
    plik.write(odpowiedz.read())

obraz = cv2.imread("obrazek.jpg")

obraz_szary = cv2.cvtColor(obraz, cv2.COLOR_BGR2GRAY)

plt.figure()
plt.hist(obraz_szary.ravel(), bins=256, range=[0, 256])
plt.title("Histogram obrazu w skali szarości")
plt.xlabel("Jasność piksela (0-255)")
plt.ylabel("Liczba pikseli")
plt.savefig("histogram_oryginal.png")

print("Histogram został zapisany jako histogram_oryginal.png")

kolory = ('b', 'g', 'r')
nazwy_kolorow = ('Niebieski', 'Zielony', 'Czerwony')

plt.figure()
plt.title("Histogram dla 3 kanałów kolorów (RGB)")
plt.xlabel("Jasność piksela (0-255)")
plt.ylabel("Liczba pikseli")

for i, kolor in enumerate(kolory):
    histogram_kanalu = cv2.calcHist([obraz], [i], None, [256], [0, 256])
    plt.plot(histogram_kanalu, color=kolor, label=nazwy_kolorow[i])

plt.legend()
plt.savefig("histogram_rgb.png")
print("Zapisano histogram_rgb.png")

srednia_jasnosc = obraz_szary.mean()
odchylenie_std = obraz_szary.std()

print(f"Średnia jasność zdjęcia: {srednia_jasnosc:.2f}")
print(f"Odchylenie standardowe (kontrast): {odchylenie_std:.2f}")

if srednia_jasnosc < 50:
    ocena = "Zdjęcie jest niedoświetlone (za ciemne)."
elif srednia_jasnosc > 200:
    ocena = "Zdjęcie jest prześwietlone (za jasne)."
elif odchylenie_std < 40:
    ocena = "Zdjęcie ma słaby kontrast."
else:
    ocena = "Zdjęcie ma dobrą jakość i poprawny kontrast."

print("Ocena jakości:", ocena)

if odchylenie_std < 40:
    print("Słaby kontrast, Automatyczne podbicie")
    obraz_poprawiony = cv2.equalizeHist(obraz_szary)
    
    plt.figure()
    plt.imshow(obraz_poprawiony, cmap="gray")
    plt.axis("off")
    plt.savefig("01_obraz_naprawiony.png")
    
    plt.figure()
    plt.hist(obraz_poprawiony.ravel(), bins=256, range=[0, 256])
    plt.title("Histogram po podbiciu kontrastu")
    plt.xlabel("Jasność piksela (0-255)")
    plt.ylabel("Liczba pikseli")
    plt.savefig("histogram_naprawiony.png")
    
    print("Zapisano poprawione zdjęcie (01_obraz_naprawiony.png)")